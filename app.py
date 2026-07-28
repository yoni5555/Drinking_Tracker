import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime, timedelta
st.set_page_config(page_title="ןכוס םימה חפשמהk,K`=*jןכוס םימה חפשמה*=j4|ןכוס םימה יתחפשמה", layout="centered")
Streamlitj7`jC

*jk|V"*jVjןכוס םימה יתחפשמהoןכוס םימה חפשמה`j7"|"7jV|
ןכוס םימה חפשמה, #

ותב םינותנה תא רומשנ ,ןמז לכבו םוקמ לכמ החפשמה ינב לכל הנימז היהת היצקילפאהש ידכדח Sheets Google ץבוק ורצו םכלש Drive Google-ל וסנכ1
ותב םינותנה תא רומשנ ,ןמז לכבו םוקמ לכמ החפשמה ינב לכל הנימז היהת היצקילפאהש ידכדח Sheets Google ץבוק ורצו םכלש Drive Google-ל וסנכ
ותב םינותנה תא רומשנ ,ןמז לכבו םוקמ לכמ החפשמה ינב לכל הנימז היהת היצקילפאהש ידכדח Sheets Google ץבוק ורצו םכלש Drive Google-ל וסנכ
ותב םינותנה תא רומשנ ,ןמז לכבו םוקמ לכמ החפשמה ינב לכל הנימז היהת היצקילפאהש ידכדח Sheets Google ץבוק ורצו םכלש Drive Google-ל וסנכ4
ותב םינותנה תא רומשנ ,ןמז לכבו םוקמ לכמ החפשמה ינב לכל הנימז היהת היצקילפאהש ידכדח Sheets Google ץבוק ורצו םכלש Drive Google-ל וסנכ5

ותב םינותנה תא רומשנ ,ןמז לכבו םוקמ לכמ החפשמה ינב לכל הנימז היהת היצקילפאהש ידכדח Sheets Google ץבוק ורצו םכלש Drive Google-ל וסנכ6

conn = st.connection("gsheets", type=GSheetsConnection)
# ןנעהמ םינותנה תאירקVחפשמה םימה ןכוסjk*kC|Cחפשמה םימה ןכוסj
*=C
try:
df_logs = conn.read(worksheet="logs", ttl="0m")
except:
df_logs = pd.DataFrame(columns=["user", "timestamp"])
try:
df_users = conn.read(worksheet="users", ttl="5m")
users = df_users["name"].tolist()
except:
users = ["=" ,"
"]
def get_current_day_start():
now = datetime.now()
start_today = now.replace(hour=4, minute=0, second=0, microsecond=0)
if now < start_today:
start_today = start_today - timedelta(days=1)
return start_today
st.markdown("<style>.stApp { direction: rtl; } button { width: 100% !important; }</
style>", unsafe_allow_html=True)
("יתחפשמה םימה ןכוס|4j=*חפשמה םימה ןכוסj`=*K,kחפשמה םימה ןכוס ")title.st
st.caption("*,K`=*j747jןכוס םימה חפשמהCV4C|ןכוס םימה יתחפשמה|=jC

jןכוס םימה חפשמהV=`Cjןכוס םימה חפשמהC|kC*")

selected_user = st.selectbox("|ןכוס םימה חפשמה`4

j*k|`jןכוס םימה חפשמה"?=, users)
:("primary="type ,`!"kחפשמה םימה ןכוסkחפשמה םימה ןכוסj4|יתחפשמה םימה ןכוסj=חפשמה םימה ןכוס ")button.st if
new_row = pd.DataFrame([{"user": selected_user, "timestamp":
datetime.now().strftime("%Y-%m-%d %H:%M:%S")}])
df_logs = pd.concat([df_logs, new_row], ignore_index=True)

#
4|j"|"*7j`חפשמה םימה ןכוסoיתחפשמה םימה ןכוסj
C
conn.update(worksheet="logs", data=df_logs)
st.toast(f"|

4*j74 {selected_user}! *=`VCjןכוס םימה חפשמה=jןכוס םימה יתחפשמה|4.", icon=" ")

st.rerun()
cutoff_time = get_current_day_start()
if not df_logs.empty:
df_logs["timestamp"] = pd.to_datetime(df_logs["timestamp"])
user_today_logs = df_logs[(df_logs["user"] == selected_user) &
(df_logs["timestamp"] >= cutoff_time)]
cups_count = len(user_today_logs)
else:
cups_count = 0

st.subheader(f"7`j*ןכוס םימה ןכוסחפשמה םימה חפשמהk`*j

s= {selected_user} |ןכוס םימה חפשמה*:("
st.metric(label="|VKןכוס םימה יתחפשמהC`jk|ןכוס םימה יתחפשמה|4", value=f"{cups_count} k|ןכוס םימה יתחפשמה|4("
if cups_count < 5:
st.error(" (!|

j*k`) |")

elif cups_count <= 10:

("s=)
|*kןנעהמ םינותנה תאירקjחפשמה םימה ןכוסK(" (*warning.st
else:

("חפשמה םימה ןכוסV|ןנעהמ םינותנה תאירק (=

|7*!) ")success.st
st.progress(min(cups_count / 12, 1.0))
if cups_count > 0:
(":םויה ךלש הייתשה ינמז=Cחפשמה םימה ןכוסj`*kחפשמה םימה ןכוסחפשמה םימה ןכוס*j`7j*חפשמה םימה ןכוס| ")write.st
user_today_logs["*

`"] = user_today_logs["timestamp"].dt.strftime("%H:%M")

st.dataframe(user_today_logs[["*

`"]].reset_index(drop=True),

use_container_width=True)