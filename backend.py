from dotenv import load_dotenv
load_dotenv()

from datetime import datetime, timedelta
import os
from supabase import create_client


url= os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

supabase = create_client(url, key)

##INSERTING DATA##
#data = supabase.table("todo").select("id,name").execute()
#print(data)

##MAKING DATE AND TIME BASED ON LOCATION##
#created_at = datetime.utcnow() - timedelta(hours=2)
#data = supabase.table("todo").insert({"name":"Todo 3", "created_at": str(created_at)}).execute()

##UPDATING DATA##
#data = supabase.table("todo").update({"name": "updated name"}).eq("id", 1).execute()

##DELETING DATA##
data = supabase.table("todo").delete().eq("id", 1).execute()

#data = supabase.table("todo").select("*").execute()
#print(data)