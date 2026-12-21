from datetime import datetime


def consume(job, response, state, config):
    for item in response['data']['items']:
        if not item.get('id'):
            raise ValueError('Missing record ID')
        row = project(item, config)
        if row is not None:
            state['rows'].setdefault(str(item['id']), row)
    page = response['page']
    if page['has_more'] is False:
        return True
    cursor = page['next_cursor']
    if not cursor or cursor in state['seen']:
        raise ValueError('Missing or repeated cursor')
    state['cursor'] = cursor
    state['seen'].append(cursor)
    if page.get('cursor_expires_at'):
        state['expires'] = datetime.fromisoformat(page['cursor_expires_at'].replace('Z', '+00:00')).timestamp()
    return False


def files(folder, state, save):
    pass

NAME = 'xingtu-shortlist'
COLUMNS = 'id name followers cpm_cny expected_views median_views_30d'.split()


def plan(c):
    if not c['query'].strip() or not all(type(c[k]) is int and c[k] > 0 for k in ('followers_min', 'cpm_max')):
        raise ValueError('Supply a topic, positive follower floor and CPM ceiling')
    return [('douyin/xingtu/creators/search', dict(query=c['query'], search_type='content',
             followers_min=c['followers_min'], cpm_max=c['cpm_max']), '0.004')]


def project(item, c):
    ext = item.get('ext') or {}
    cpm = ext.get('cpm_integrated')
    followers = (item.get('metrics') or {}).get('followers')
    if followers is None or followers < c['followers_min'] or cpm is None or not 0 <= cpm <= c['cpm_max']:
        return None
    return dict(id=item['id'], name=item.get('name'), followers=followers, cpm_cny=cpm,
                expected_views=ext.get('expected_views'), median_views_30d=ext.get('median_views_30d'))
