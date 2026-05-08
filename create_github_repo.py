import json
import os
import urllib.request
import urllib.error

user = 'jale080627hmcmpda4-hub'
token = os.getenv('GITHUB_TOKEN', '')
if not token:
    raise SystemExit('ERROR: Se requiere la variable de entorno GITHUB_TOKEN')
repo = 'AppCursos'
url = 'https://api.github.com/user/repos'

payload = {
    'name': repo,
    'private': False,
    'description': 'Repositorio de AppCursos creado desde el entorno local',
    'has_issues': True,
    'has_projects': False,
    'has_wiki': False,
}

data = json.dumps(payload).encode('utf-8')
headers = {
    'Authorization': 'token ' + token,
    'User-Agent': 'GitHub-Repo-Creator',
    'Accept': 'application/vnd.github+json',
}

req = urllib.request.Request(url, data=data, headers=headers)
try:
    with urllib.request.urlopen(req) as response:
        print('OK', response.status)
        print(response.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print('ERROR', e.code)
    print(e.read().decode('utf-8'))
except Exception as e:
    print('EXCEPTION', e)
