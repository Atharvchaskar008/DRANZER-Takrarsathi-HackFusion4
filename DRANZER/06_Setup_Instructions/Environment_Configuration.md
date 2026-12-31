# Environment settings: Team DRANZER, Takrarsathi

Names only. **No value of ours is in this repository.** For a local start none of them is needed. For Docker or a server, put your own values in a file `.env` and never commit it.

| Name | What it is for |
|---|---|
| `APP_ENV` | `development` or `production` |
| `BACKEND_PORT` | Port of the backend |
| `JWT_SECRET` | Signs the citizens' sessions |
| `DEMO_OFFICER_PASSCODE` | First password of the login `collector` |
| `OFFICER_SESSION_HOURS` | How long an officer stays signed in |
| `ANONYMOUS_TOKEN_EXPIRE_HOURS` | How long a session lasts |
| `CITIZEN_IDENTITY_PEPPER` | Protects stored phone numbers |
| `CITIZEN_OTP_PROVIDER` | Login codes by phone |
| `CITIZEN_OTP_MAX_ATTEMPTS` | Login codes by phone |
| `CITIZEN_OTP_WINDOW_SECONDS` | Login codes by phone |
| `DEV_CITIZEN_MOCK_OTP` | Login codes by phone |
| `TRUSTED_PROXY_IPS` | Trusted proxy addresses |
| `ALLOWED_ORIGINS` | Websites that may call the server |
| `DATABASE_URL` | Address of PostgreSQL. Empty: memory only |
| `SUPABASE_URL` | Supabase project and private photo storage |
| `SUPABASE_ANON_KEY` | Supabase project and private photo storage |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase project and private photo storage |
| `SUPABASE_STORAGE_BUCKET` | Supabase project and private photo storage |
| `REQUIRE_REMOTE_STORAGE` | Refuse to start without remote photo storage |
| `MODAL_ML_ENDPOINT` | Optional extra model server and its limits |
| `MODAL_API_TOKEN` | Optional extra model server and its limits |
| `MODAL_TIMEOUT_SECONDS` | Optional extra model server and its limits |
| `MODAL_CB_FAILURE_THRESHOLD` | Optional extra model server and its limits |
| `MODAL_CB_RECOVERY_SECONDS` | Optional extra model server and its limits |
| `GEMINI_API_KEY` | Google Gemini: reading and text vectors |
| `GEMINI_MODEL` | Google Gemini: reading and text vectors |
| `GEMINI_EMBEDDING_MODEL` | Google Gemini: reading and text vectors |
| `EMBEDDING_DIMENSIONS` | Size of the text vectors |
| `SARVAM_API_KEY` | Sarvam: speech, chat and sorting |
| `ALLOW_CLOUD_MEDIA` | Allow sending sound to a cloud service |
| `REDIS_REST_URL` | Optional cache |
| `REDIS_REST_TOKEN` | Optional cache |
| `ELEVENLABS_API_KEY` | Backup voice |
| `ELEVENLABS_VOICE_ID` | Backup voice |
| `ELEVENLABS_MODEL_ID` | Backup voice |
| `LANGFUSE_PUBLIC_KEY` | Decision traces |
| `LANGFUSE_SECRET_KEY` | Decision traces |
| `LANGFUSE_BASE_URL` | Decision traces |
| `NOTIFICATION_MODE` | `mock` sends nothing; `live` sends real messages |
| `TEST_CONTACTS` | Only these contacts get messages |
| `TWILIO_ACCOUNT_SID` | Codes, calls and SMS |
| `TWILIO_AUTH_TOKEN` | Codes, calls and SMS |
| `TWILIO_FROM_NUMBER` | Codes, calls and SMS |
| `TWILIO_WHATSAPP_FROM` | Codes, calls and SMS |
| `SUPERVISOR_PHONES` | Who hears about late cases |
| `SUPERVISOR_EMAILS` | Who hears about late cases |
| `SIMULATE_UPDATES` | Write down updates without sending |
| `PUBLIC_BASE_URL` | Public address of the server |
| `DEMO_SERVER_URL` | Second server with made-up cases |
| `TWILIO_API_KEY_SID` | Codes, calls and SMS |
| `TWILIO_API_KEY_SECRET` | Codes, calls and SMS |
| `TWILIO_VERIFY_SERVICE_SID` | Codes, calls and SMS |
| `GMAIL_ADDRESS` | Mailbox that sends work orders |
| `GMAIL_APP_PASSWORD` | Mailbox that sends work orders |
| `WORK_ORDER_EMAIL_TO` | Addresses for work orders and incoming email |
| `EMAIL_INTAKE_TO` | Addresses for work orders and incoming email |
| `WHATSAPP_GATEWAY_SECRET` | Shared secret of the WhatsApp gateway |
| `TEXTBEE_API_KEY` | SMS through an own Android phone |
| `TEXTBEE_WEBHOOK_SECRET` | SMS through an own Android phone |
| `WORK_ORDER_WEBHOOK_URL` | Signed messages to department systems |
| `WORK_ORDER_WEBHOOK_SECRET` | Signed messages to department systems |
| `GOOGLE_MAPS_API_KEY` | Names the area of a GPS point |
| `CITIZEN_APP_URL` | Public address of the app or dashboard |
| `DASHBOARD_URL` | Public address of the app or dashboard |
| `AUTO_RESOLVE_CONFIDENCE_THRESHOLD` | Lowest confidence for automatic work |
| `DUPLICATE_SIMILARITY_THRESHOLD` | When two reports count as similar |
| `DUPLICATE_TIME_WINDOW_DAYS` | When two reports count as similar |
