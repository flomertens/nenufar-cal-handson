"""Download and unpack the observation into data/obs.MS (uses $GITHUB_TOKEN while the repo is private)."""
import json
import os
import tarfile
import urllib.error
import urllib.request
from pathlib import Path

API = 'https://api.github.com/repos/flomertens/nenufar-cal-handson/releases/tags/data-v1'


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


data = Path(__file__).parent / 'data'
if (data / 'obs.MS').is_dir():
    raise SystemExit('data/obs.MS already there')
data.mkdir(exist_ok=True)

token = os.environ.get('GITHUB_TOKEN')
auth = {'Authorization': f'Bearer {token}'} if token else {}
with urllib.request.urlopen(urllib.request.Request(API, headers=auth)) as r:
    asset = json.load(r)['assets'][0]['url']

# The asset URL redirects to a signed download link, which must be fetched without the token
req = urllib.request.Request(asset, headers={**auth, 'Accept': 'application/octet-stream'})
try:
    link = urllib.request.build_opener(NoRedirect).open(req).url
except urllib.error.HTTPError as e:
    link = e.headers['Location']

print('Downloading obs.MS (1.1 GB)...', flush=True)
with urllib.request.urlopen(link) as r, tarfile.open(fileobj=r, mode='r|gz') as tar:
    tar.extractall(data)
print('data/obs.MS ready')
