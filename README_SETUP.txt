THE STAGE CAFE & CAKE BAR — CLOUD POS SETUP
================================================

WHAT THIS PACKAGE DOES
- One POS website can be opened on Android and Windows.
- Supabase email/password login.
- Orders saved on Phone are inserted into shared cloud storage.
- Windows signed in to the same Supabase project receives new orders live.
- Windows device set as "Windows / Printer Station" sends incoming KOT/BOT jobs
  to the configured Kitchen and Bar printers through the local print bridge.
- Dining customer name/phone remain hidden; other service types retain them.

IMPORTANT: CLOUD CONNECTION NEEDS YOUR OWN SUPABASE PROJECT
The website code is prepared, but it cannot share data until you create a
Supabase project and enter its Project URL and publishable/anon key on BOTH
devices. These are not included because they belong to your account.

STEP 1 — CREATE THE CLOUD DATABASE
1. Open https://supabase.com/ and create a project.
2. In the project dashboard, open SQL Editor -> New query.
3. Open the supplied supabase_setup.sql, copy all its contents, paste into SQL
   Editor and click Run.
4. In Project Settings -> API, copy the Project URL and the publishable key
   (or legacy anon/public key). NEVER use the secret/service_role key in this
   website or send it in chat.

STEP 2 — PREPARE LOGIN
1. In Supabase Authentication -> Providers -> Email, keep Email enabled.
2. For easier first setup, you can turn off Confirm email temporarily; otherwise
   users must click the confirmation email before their first login.
3. Create the same login account for the POS devices (or create separate
   accounts for staff). Use a strong password.

STEP 3 — PHONE SETUP
1. Open the POS website on Android.
2. In Cloud Login & Device Setup, enter Project URL and publishable/anon key.
3. Device name: Cafe Phone. Device role: Phone / Order Device.
4. Tap Save Cloud Setup.
5. Enter email/password in the login window and tap Login.
6. Status should say Cloud connected / Live orders enabled.

STEP 4 — WINDOWS + PRINTER SETUP
1. Open the same POS website on Windows Chrome/Edge.
2. Enter the exact same Project URL and publishable/anon key.
3. Device name: Cafe POS Printer. Device role: Windows / Printer Station.
4. Tap Save Cloud Setup and login using the same account (or another account
   created in the same Supabase project).
5. Extract this ZIP on the Windows computer.
6. Install Python 3 if needed, then double-click START_PRINT_BRIDGE.bat.
   Keep the terminal window open.
7. In Printer Setup, keep bridge URL http://127.0.0.1:8765 and test both printers.
8. Keep the Windows POS browser tab open and connected. New cloud orders will
   appear in its Saved Orders and the printer station will route food items to
   192.168.1.137:9100 and Juice/Beverage/Water/Soft Drinks/Desserts to
   192.168.1.138:9100. The customer bill is sent to printer 02 when Print Bill
   is pressed on the Windows POS.

NETWORK / PRINT NOTES
- Phone, Windows computer and printers should be on the same Wi-Fi/LAN where
  required for local printing. Phone only sends the order to the cloud.
- The Windows computer is the printer station. It must remain awake, online,
  logged in, with the POS tab open and print_bridge.py running.
- Printer IPs in this package are the values previously supplied:
  Kitchen 192.168.1.137, Bar/Bill 192.168.1.138, raw TCP 9100.
- If router IP addresses change, update them in index.html and print_bridge.py.
- GitHub Pages is static hosting; it does not run the Python printer bridge.
- If Cloud Sync status reports a database error, check that supabase_setup.sql
  was run in the correct project and that the URL/key pair matches on both
  devices.

SECURITY / OPERATIONS
- Do not put the Supabase secret/service_role key in the browser.
- Anyone you allow to create an account in this Supabase project can access
  shared restaurant orders under the included authenticated-user policies.
  Restrict staff account creation/invitations to trusted staff.
- This is a starter multi-device POS sync layer, not a fully audited accounting
  system. Test with sample orders before using for live sales.
- Do not use multiple independent local bill counters as an accounting-grade
  globally sequential invoice number. A server-side invoice sequence and
  role permissions should be added before production deployment.


REFERENCE PRINT FORMATS
- KOT/BOT ticket follows the supplied 80mm sample: heading, table, bill number, steward/date, Item/Qty, END.
- Customer Bill opens the formatted 80mm invoice with the cafe logo, KIRILLAWALA, telephone, invoice number, order details, item columns and totals.
- Browser print dialogs may require selecting the correct 80mm printer. Direct printer test is still required on-site.
