import os
from dotenv import load_dotenv
from github import Github, Auth

load_dotenv()

g_token = os.getenv("GITHUB_TOKEN")
g = Github(auth=Auth.Token(g_token))
repo = g.get_repo("nbianco0/agentic_sandbox")