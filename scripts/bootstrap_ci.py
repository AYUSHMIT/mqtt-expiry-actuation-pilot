#!/usr/bin/env python3
"""Initialize only the disposable GitHub Actions Home Assistant lab.

Uses the stock onboarding/auth/config-flow APIs from HA 2026.9.2.
Refuses existing users; credentials stay in the ephemeral runner environment.
"""
import http.client
import json
import os
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = 'http://127.0.0.1:18123'
CLIENT = BASE + '/'


def request(path, data=None, token=None, form=False):
    headers = {}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    if data is not None:
        headers['Content-Type'] = ('application/x-www-form-urlencoded' if form
                                   else 'application/json')
        data = (urllib.parse.urlencode(data) if form else json.dumps(data)).encode()
    req = urllib.request.Request(BASE + path, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def wait_ready():
    deadline = time.monotonic() + 300
    while time.monotonic() < deadline:
        try:
            return request('/api/onboarding')
        except (OSError, http.client.HTTPException):
            time.sleep(3)
    raise RuntimeError('Home Assistant did not start within five minutes.')


def main():
    if os.environ.get('GITHUB_ACTIONS') != 'true' or not os.environ.get('GITHUB_ENV'):
        raise SystemExit('This helper is only for the disposable GitHub Actions lab.')
    steps = wait_ready()
    if not any(s['step'] == 'user' and not s['done'] for s in steps):
        raise SystemExit('Refusing to alter an already-onboarded Home Assistant instance.')
    user = request('/api/onboarding/users', {
        'name': 'Disposable CI lab', 'username': 'ci_lab',
        'password': secrets.token_urlsafe(32), 'client_id': CLIENT, 'language': 'en',
    })
    auth = request('/auth/token', {
        'grant_type': 'authorization_code', 'code': user['auth_code'], 'client_id': CLIENT,
    }, form=True)
    token = auth['access_token']
    print('::add-mask::' + token)
    flow = request('/api/config/config_entries/flow', {
        'handler': 'mqtt', 'show_advanced_options': True,
    }, token)
    if flow.get('type') != 'form' or flow.get('step_id') != 'broker':
        raise RuntimeError('Unexpected MQTT configuration flow: ' + str(flow.get('type')))
    configured = request('/api/config/config_entries/flow/' + flow['flow_id'], {
        'broker': 'broker', 'port': 1883, 'protocol': '5',
        'other_settings': {'set_ca_cert': 'off', 'set_client_cert': False, 'transport': 'tcp'},
    }, token)
    if configured.get('type') != 'create_entry':
        raise RuntimeError('MQTT setup failed: ' + str(configured.get('errors', {})))
    with open(os.environ['GITHUB_ENV'], 'a') as env:
        env.write('HA_TOKEN=' + token + '\n')
    print('Configured the stock MQTT 5 integration in the disposable lab.')


if __name__ == '__main__':
    main()
