-- The Stage Cafe & Cake Bar shared POS orders
-- Run this entire script in Supabase Dashboard -> SQL Editor -> New query.
create table if not exists public.stage_orders (
  id uuid primary key default gen_random_uuid(),
  order_data jsonb not null,
  created_by uuid not null references auth.users(id) on delete restrict,
  device_name text not null default 'POS Device',
  created_at timestamptz not null default now()
);

alter table public.stage_orders enable row level security;

drop policy if exists "Authenticated POS users can read orders" on public.stage_orders;
create policy "Authenticated POS users can read orders"
on public.stage_orders for select to authenticated using (true);

drop policy if exists "Authenticated POS users can add orders" on public.stage_orders;
create policy "Authenticated POS users can add orders"
on public.stage_orders for insert to authenticated
with check (auth.uid() = created_by);

drop policy if exists "Authenticated POS users can update orders" on public.stage_orders;
create policy "Authenticated POS users can update orders"
on public.stage_orders for update to authenticated
using (true) with check (true);

grant select, insert, update on public.stage_orders to authenticated;

-- Enable Supabase Realtime for new/updated orders.
do $$
begin
  if not exists (
    select 1 from pg_publication_tables
    where pubname = 'supabase_realtime'
      and schemaname = 'public'
      and tablename = 'stage_orders'
  ) then
    alter publication supabase_realtime add table public.stage_orders;
  end if;
end $$;
