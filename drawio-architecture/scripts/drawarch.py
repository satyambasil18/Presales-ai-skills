"""drawarch.py - house-style draw.io architecture generator.  Layout: inputs column -> cloud boundary (numbered capability groups in rows, security & ops band) -> outputs column -> flow legend. Every node sits on a grid slot, every edge is routed here (orthogonal, explicit waypoints) around icons, labe"""
import base64, html, math, re, os, xml.sax.saxutils as sx
INK = '#2B2B2B'
SUBCLR = '#555555'
TONES = {'teal': ('#F3FBFC', '#00838F', '#00838F'), 'blue': ('#F4F9FE', '#0078D4', '#0078D4'), 'grey': ('#f5f5f5', '#666666', '#333333'), 'purple': ('#F8F5FC', '#6A1B9A', '#6A1B9A'), 'orange': ('#FFF8F2', '#D35400', '#D35400'), 'ops': ('#F7F9FA', '#455A64', '#455A64')}
_SI = os.path.expanduser(os.environ.get('SIMPLE_ICONS_DIR', '~/.cache/simple-icons'))

def _si_dir():
 icons = os.path.join(_SI, 'package', 'icons')
 if not os.path.isdir(icons):
  import subprocess, tarfile, glob
  os.makedirs(_SI, exist_ok=True)
  subprocess.run(['npm', 'pack', 'simple-icons@16.36.0', '--silent'], cwd=_SI, check=True, capture_output=True)
  with tarfile.open(glob.glob(os.path.join(_SI, 'simple-icons-*.tgz'))[0]) as t:
   t.extractall(_SI, filter='data')
 return os.path.join(_SI, 'package')

def _logo_uri(name, color=None):
 """data URI for any simple-icons brand logo (slug e.g. databricks, snowflake, googlecloud, salesforce, sap)."""
 import json
 root = _si_dir()
 d = re.search(' d="([^"]+)"', open(os.path.join(root, 'icons', name + '.svg')).read()).group(1)
 if not color:
  meta = json.load(open(os.path.join(root, 'data', 'simple-icons.json')))
  meta = meta if isinstance(meta, list) else meta.get('icons', [])
  color = '#' + next((m['hex'] for m in meta if m.get('slug') == name), '232F3E')
 svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="{color}" d="{d}"/></svg>'
 return 'data:image/svg+xml,' + base64.b64encode(svg.encode()).decode()
AWS_C = dict(compute='#ED7100', storage='#7AA116', db='#C925D1', ai='#01A88D', analytics='#8C4FFF', integ='#E7157B', mgmt='#E7157B', sec='#DD344C', net='#8C4FFF', web='#DD344C', biz='#DD344C', iot='#7AA116', dark='#232F3E', grey='#7D8998')
AWS = {'lambda': ('lambda', None, 'compute'), 'ec2': ('ec2', None, 'compute'), 'ecs': ('ecs', None, 'compute'), 'fargate': ('fargate', None, 'compute'), 'eks': ('eks', None, 'compute'), 'batch': ('batch', None, 'compute'), 'app_runner': ('app_runner', None, 'compute'), 'amplify': ('amplify', None, 'web'), 'bedrock': ('bedrock', None, 'ai'), 'agentcore': ('bedrock_agentcore', None, 'ai'), 'sagemaker': ('sagemaker', None, 'ai'), 'textract': ('textract', None, 'ai'), 'comprehend': ('comprehend', None, 'ai'), 'transcribe': ('transcribe', None, 'ai'), 'translate': ('translate', None, 'ai'), 'polly': ('polly', None, 'ai'), 'rekognition': ('rekognition', None, 'ai'), 'kendra': ('kendra', None, 'ai'), 'lex': ('lex', None, 'ai'), 'sm_model': (None, 'sagemaker_model', 'ai'), 'sm_notebook': (None, 'sagemaker_notebook', 'ai'), 'sm_train': (None, 'sagemaker_train', 'ai'), 's3': ('s3', None, 'storage'), 'bucket': (None, 'bucket', 'storage'), 's3_vectors': (None, 's3_vectors', 'storage'), 'dynamodb': ('dynamodb', None, 'db'), 'aurora': ('aurora', None, 'db'), 'rds': ('rds', None, 'db'), 'elasticache': ('elasticache', None, 'db'), 'neptune': ('neptune', None, 'db'), 'opensearch': ('elasticsearch_service', None, 'analytics'), 'redshift': ('redshift', None, 'analytics'), 'athena': ('athena', None, 'analytics'), 'glue': ('glue', None, 'analytics'), 'emr': ('emr', None, 'analytics'), 'kinesis': ('kinesis_data_streams', None, 'analytics'), 'msk': ('managed_streaming_for_kafka', None, 'analytics'), 'lake_formation': ('lake_formation', None, 'analytics'), 'quicksight': ('quicksight', None, 'analytics'), 'quick': ('quick_suite', None, 'biz'), 'step_functions': ('step_functions', None, 'integ'), 'eventbridge': ('eventbridge', None, 'integ'), 'scheduler': (None, 'eventbridge_scheduler', 'integ'), 'sqs': ('sqs', None, 'integ'), 'sns': ('sns', None, 'integ'), 'api_gateway': ('api_gateway', None, 'integ'), 'appsync': ('appsync', None, 'integ'), 'ses': ('simple_email_service', None, 'biz'), 'end_user_messaging': ('end_user_messaging', None, 'biz'), 'connect': ('connect', None, 'biz'), 'transfer_family': ('transfer_family', None, 'storage'), 'cloudfront': ('cloudfront', None, 'net'), 'cognito': ('cognito', None, 'sec'), 'waf': ('waf', None, 'sec'), 'kms': ('key_management_service', None, 'sec'), 'secrets_manager': ('secrets_manager', None, 'sec'), 'macie': ('macie', None, 'sec'), 'guardduty': ('guardduty', None, 'sec'), 'iam': ('identity_and_access_management', None, 'sec'), 'cloudwatch': ('cloudwatch', None, 'mgmt'), 'cloudtrail': ('cloudtrail', None, 'mgmt'), 'iot_core': ('iot_core', None, 'iot'), 'iot_sitewise': ('iot_sitewise', None, 'iot'), 'greengrass': ('greengrass', None, 'iot'), 'user': (None, 'user', 'dark'), 'users': (None, 'users', 'dark'), 'auth_user': (None, 'authenticated_user', 'dark'), 'documents': (None, 'documents', 'dark'), 'email': (None, 'email', 'dark'), 'mobile': (None, 'mobile_client', 'dark'), 'client': (None, 'client', 'dark'), 'datacenter': (None, 'corporate_data_center', 'grey'), 'plc': (None, 'iot_thing_plc', 'iot')}
AZ = 'img/lib/azure2/'
AZURE = {'foundry': 'ai_machine_learning/AI_Foundry.svg', 'foundry_models': 'ai_machine_learning/Foundry_Models.svg', 'foundry_agent': 'ai_machine_learning/Foundry_Agent_Service.svg', 'foundry_iq': 'ai_machine_learning/AI_Foundry_IQ.svg', 'openai': 'ai_machine_learning/Azure_OpenAI.svg', 'aml': 'ai_machine_learning/Machine_Learning.svg', 'aml_train': 'ai_machine_learning/Machine_Learning_Studio_Web_Service_Plans.svg', 'doc_intel': 'ai_machine_learning/Form_Recognizers.svg', 'speech': 'ai_machine_learning/Speech_Services.svg', 'language': 'ai_machine_learning/Language_Services.svg', 'vision': 'ai_machine_learning/Computer_Vision.svg', 'content_safety': 'ai_machine_learning/Content_Safety.svg', 'translator': 'ai_machine_learning/Translator_Text.svg', 'bot': 'ai_machine_learning/Bot_Services.svg', 'ai_services': 'ai_machine_learning/Cognitive_Services.svg', 'ai_search': 'app_services/Search_Services.svg', 'video_indexer': 'other/Azure_Video_Indexer.svg', 'functions': 'compute/Function_Apps.svg', 'app_service': 'app_services/App_Services.svg', 'container_apps': 'other/Worker_Container_App.svg', 'aks': 'containers/Kubernetes_Services.svg', 'vm': 'compute/Virtual_Machine.svg', 'acr': 'containers/Container_Registries.svg', 'blob': 'storage/Storage_Accounts.svg', 'adls': 'storage/Data_Lake_Storage_Gen1.svg', 'cosmos': 'databases/Azure_Cosmos_DB.svg', 'sql': 'databases/SQL_Database.svg', 'postgres': 'databases/Azure_Database_PostgreSQL_Server.svg', 'redis': 'databases/Azure_Managed_Redis.svg', 'data_factory': 'databases/Data_Factory.svg', 'synapse': 'analytics/Azure_Synapse_Analytics.svg', 'databricks': 'analytics/Azure_Databricks.svg', 'event_hubs': 'analytics/Event_Hubs.svg', 'stream_analytics': 'analytics/Stream_Analytics_Jobs.svg', 'purview': 'databases/Azure_Purview_Accounts.svg', 'apim': 'integration/API_Management_Services.svg', 'ai_gateway': 'integration/AI_Gateway.svg', 'logic_apps': 'integration/Logic_Apps.svg', 'service_bus': 'integration/Service_Bus.svg', 'event_grid': 'integration/Event_Grid_Subscriptions.svg', 'queue': 'general/Storage_Queue.svg', 'front_door': 'networking/Front_Doors.svg', 'app_gateway': 'networking/Application_Gateways.svg', 'private_link': 'networking/Private_Link.svg', 'firewall': 'networking/Firewalls.svg', 'entra': 'other/Entra_Identity.svg', 'managed_identity': 'identity/Managed_Identities.svg', 'key_vault': 'security/Key_Vaults.svg', 'sentinel': 'security/Azure_Sentinel.svg', 'defender': 'security/Azure_Defender.svg', 'monitor': 'management_governance/Monitor.svg', 'app_insights': 'devops/Application_Insights.svg', 'log_analytics': 'management_governance/Log_Analytics_Workspaces.svg', 'power_bi': 'power_platform/PowerBI.svg', 'power_apps': 'power_platform/PowerApps.svg', 'power_automate': 'power_platform/PowerAutomate.svg', 'copilot_studio': 'power_platform/CopilotStudio.svg', 'iot_hub': 'iot/IoT_Hub.svg'}
GCP3 = {'vertex_ai': 'vertexai', 'bigquery': 'bigquery', 'cloud_run': 'cloudrun', 'gke': 'gke', 'gcs': 'cloud_storage', 'alloydb': 'alloydb', 'cloud_sql': 'cloudsql', 'spanner': 'cloudspanner', 'compute_engine': 'computeengine', 'apigee': 'apigee', 'scc': 'securitycommandcenter'}

def icon_style(key, cloud):
 """Return the shape part of an icon style. key = 'aws.lambda' | 'azure.functions' | 'gcp.bigquery' | 'logo.databricks' | 'style:<raw draw.io style>' (e.g. from draw.io search_shapes)."""
 if key.startswith('style:'):
  return key[6:].rstrip(';') + ';'
 ns, _, k = key.partition('.')
 if ns == 'aws':
  res, shp, col = AWS[k]
  c = AWS_C[col]
  if res:
   return f'sketch=0;outlineConnect=0;fillColor={c};strokeColor=#ffffff;dashed=0;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.{res};aspect=fixed;'
  return f'sketch=0;outlineConnect=0;fillColor={c};strokeColor=none;dashed=0;pointerEvents=1;shape=mxgraph.aws4.{shp};aspect=fixed;'
 if ns == 'azure':
  if k == 'user':
   return 'shape=mxgraph.azure.user;fillColor=#00BEF2;strokeColor=none;'
  return f'image;aspect=fixed;points=[];image={AZ}{AZURE[k]};'
 if ns == 'gcp':
  return f'sketch=0;aspect=fixed;pointerEvents=1;shape=mxgraph.gcp3.{GCP3[k]};fillColor=#4285F4;strokeColor=none;'
 if ns == 'logo':
  name, _, color = k.partition(':')
  return f'shape=image;aspect=fixed;imageAspect=0;image={_logo_uri(name, color or None)};'
 raise KeyError(key)

def icon_short(key):
 return key.split('.')[-1].split(':')[0][:10] if not key.startswith('style:') else 'icon'

class R:
 __slots__ = ('x', 'y', 'w', 'h')

 def __init__(s, x, y, w, h):
  s.x, s.y, s.w, s.h = (x, y, w, h)

 @property
 def r(s):
  return s.x + s.w

 @property
 def b(s):
  return s.y + s.h

 @property
 def cx(s):
  return s.x + s.w / 2

 @property
 def cy(s):
  return s.y + s.h / 2

 def inflate(s, d):
  return R(s.x - d, s.y - d, s.w + 2 * d, s.h + 2 * d)

 def hits(s, o):
  return s.x < o.r and o.x < s.r and (s.y < o.b) and (o.y < s.b)

 def __repr__(s):
  return f'R({s.x:.0f},{s.y:.0f},{s.w:.0f},{s.h:.0f})'

def seg_hits_rect(p, q, r):
 (x1, y1), (x2, y2) = (p, q)
 if x1 == x2:
  lo, hi = sorted((y1, y2))
  return r.x < x1 < r.r and lo < r.b and (r.y < hi)
 lo, hi = sorted((x1, x2))
 return r.y < y1 < r.b and lo < r.r and (r.x < hi)

def text_w(s, size=12, bold=True):
 s = html.unescape(re.sub('<[^>]+>', '', s))
 return len(s) * size * (0.6 if bold else 0.53) + 4

def esc(s):
 return html.escape(s, quote=False)

def circled(n):
 return chr(9312 + n - 1) if 1 <= n <= 20 else f'({n})'

class Node:

 def __init__(s, nid, icon, name, sub, size, label):
  s.id, s.icon, s.name, s.sub, s.size, s.label = (nid, icon, name, sub, size, label)
  s.rect = None

 def label_rect(s):
  subs = s.sub if isinstance(s.sub, list) else [s.sub] if s.sub else []
  w = max([text_w(s.name, 12, True)] + [text_w(x, 10, False) for x in subs])
  h = 16 + 13 * len(subs)
  r = s.rect
  if s.label == 'right':
   return R(r.r + 4, r.cy - h / 2, w, h)
  if s.label == 'left':
   return R(r.x - 4 - w, r.cy - h / 2, w, h)
  y = r.y - h - 2 if s.label == 'top' else r.b + 2
  return R(r.cx - w / 2, y, w, h)

 def value(s):
  subs = s.sub if isinstance(s.sub, list) else [s.sub] if s.sub else []
  v = esc(s.name)
  if subs:
   v += f'<br><span style="font-size:10px;color:{SUBCLR};font-weight:normal">' + '<br>'.join((esc(x) for x in subs)) + '</span>'
  return v

class Group:

 def __init__(s, gid, title, cols, num, tone, phase, width):
  s.id, s.title, s.cols, s.num, s.tone, s.phase, s.min_w = (gid, title, cols, num, tone, phase, width)
  s.rect = None

 def header_rect(s):
  return R(s.rect.x + 6, s.rect.y + 4, 44 + text_w(s.title, 13) + 6, 30)

class Diagram:
 PITCH_X, PITCH_Y = (230, 160)
 ICON = {'main': 56, 'small': 44, 'ops': 40, 'actor': 48}

 def __init__(s, cloud='aws', name='Architecture', title=None, theme='dotted', boundary_label=None):
  s.cloud, s.name, s.title, s.theme = (cloud, name, title, theme)
  s.boundary_label = boundary_label
  s.rows, s.groups, s.nodes, s.edges = ([], {}, {}, [])
  s.node_group, s.slots = ({}, {})
  s.actor_boxes = {'in': [], 'out': []}
  s.inner, s.subgroups, s.ops_items = ([], [], [])
  s.legend_flow, s.legend_items, s.legend_dashed = (None, [], None)
  s._gnum = 0

 def row(s, icon_rows=2, height=None):
  s.rows.append(dict(icon_rows=icon_rows, height=height, groups=[]))
  return len(s.rows) - 1

 def group(s, row, gid, title, cols=2, tone=None, num=None, phase=False, width=None):
  """tone: None (dotted, default) | teal | blue | grey | purple | orange  (tinted theme)."""
  if num is None:
   s._gnum += 1
   num = s._gnum
  g = Group(gid, title, cols, num, tone, phase, width)
  s.groups[gid] = g
  s.rows[row]['groups'].append(gid)
  return g

 def node(s, nid, group, r, c, icon, name, sub=None, size='main', label=None):
  """r/c = icon slot row/col inside the group (floats allowed, e.g. c=0.5). label: 'top' | 'bottom' (default: top on slot row 0, bottom otherwise)."""
  n = Node(nid, icon, name, sub, size, label or ('top' if r == 0 else 'bottom'))
  s.nodes[nid] = n
  s.node_group[nid] = group
  s.slots[nid] = (r, c)
  return n

 def actor(s, nid, side, box, icon, name, sub=None, align=None, y=None, size='actor', label='bottom'):
  """Input (side='in') / output (side='out') actor in a dashed column box. align = node id whose centre-y to match (gives a straight edge), or y = absolute centre-y."""
  n = Node(nid, icon, name, sub, size, label)
  s.nodes[nid] = n
  boxes = s.actor_boxes[side]
  b = next((b for b in boxes if b['title'] == box), None)
  if not b:
   b = dict(title=box, nodes=[], rect=None)
   boxes.append(b)
  b['nodes'].append((nid, align, y))
  return n

 def edge(s, a, b, label='', both=False, dashed=False, sides=None):
  """sides=('R','L') forces exit/entry sides (L R T B)."""
  s.edges.append(dict(a=a, b=b, label=label, both=both, dashed=dashed, sides=sides))

 def subgroup(s, title, nodes, color='#6A1B9A', pad=16):
  s.subgroups.append(dict(title=title, nodes=nodes, color=color, pad=pad))

 def boundary(s, title, groups, kind='vnet', logo=None, color=None):
  """Inner boundary around groups: kind 'vnet' (Azure VNet / VPC), 'platform' (Databricks workspace, Snowflake account, on-prem). logo = icon key drawn top-left."""
  s.inner.append(dict(title=title, groups=groups, kind=kind, logo=logo, color=color))

 def ops(s, items):
  """items: list of (icon_key, name[, sub])"""
  s.ops_items = items

 def legend(s, flow=None, items=None, dashed=None):
  s.legend_flow, s.legend_items, s.legend_dashed = (flow, items or [], dashed)

 def layout(s):
  X0, Y0, GAPX, GAPY = (280, 120, 25, 60)
  inner_pad_top = 40 if s.inner else 0
  y = Y0 + inner_pad_top
  s.row_rects = []
  for row in s.rows:
   n = row['icon_rows']
   h = row['height'] or 95 + (n - 1) * s.PITCH_Y + 56 + (34 if n > 1 else 0) + 12
   x = X0 + (20 if s.inner else 0)
   for gid in row['groups']:
    g = s.groups[gid]
    half = [28.0] * g.cols
    for nid, gg in s.node_group.items():
     if gg != gid:
      continue
     n, (_, c) = (s.nodes[nid], s.slots[nid])
     n.rect = R(0, 0, s.ICON[n.size], s.ICON[n.size])
     lw = n.label_rect().w
     hw = lw / 2 if n.label in ('top', 'bottom') else s.ICON[n.size] / 2 + lw + 6
     ci = min(int(round(c)), g.cols - 1)
     half[ci] = max(half[ci], hw)
    g.left = max(110, half[0] + 22)
    g.pitch = max([s.PITCH_X] + [half[i] + half[i + 1] + 40 for i in range(g.cols - 1)])
    right_m = max(110, half[-1] + 22)
    w = max(g.left + (g.cols - 1) * g.pitch + right_m, text_w(g.title, 13) + 80, g.min_w or 0)
    g.rect = R(x, y, w, h)
    x += w + GAPX
   s.row_rects.append(R(X0, y, x - X0, h))
   y += h + GAPY + (inner_pad_top if s.inner else 0)
  maxr = max((s.groups[r['groups'][-1]].rect.r for r in s.rows if r['groups']))
  for r in s.rows:
   if r['groups']:
    g = s.groups[r['groups'][-1]]
    g.rect.w += maxr - g.rect.r
  for nid, gid in s.node_group.items():
   g, (r, c), n = (s.groups[gid], s.slots[nid], s.nodes[nid])
   sz = s.ICON[n.size]
   cx = g.rect.x + g.left + c * g.pitch
   cy = g.rect.y + 95 + 28 + r * s.PITCH_Y
   n.rect = R(round(cx - sz / 2), round(cy - sz / 2), sz, sz)
  right = max((g.rect.r for g in s.groups.values()))
  bottom = max((g.rect.b for g in s.groups.values()))
  for ib in s.inner:
   rs = [s.groups[g].rect for g in ib['groups']]
   x0, y0 = (min((r.x for r in rs)) - 18, min((r.y for r in rs)) - 40)
   ib['rect'] = R(x0, y0, max((r.r for r in rs)) + 18 - x0, max((r.b for r in rs)) + 18 - y0)
   right = max(right, ib['rect'].r)
   bottom = max(bottom, ib['rect'].b)
  if s.ops_items:
   s.ops_rect = R(X0, bottom + 30, right - X0, 130)
   k = len(s.ops_items)
   lw = lambda it: max(text_w(it[1], 11), text_w(it[2], 10, False) if len(it) > 2 else 0)
   m0, m1 = (max(60, lw(s.ops_items[0]) / 2 + 16), max(60, lw(s.ops_items[-1]) / 2 + 16))
   step = (s.ops_rect.w - m0 - m1) / max(k - 1, 1)
   s.ops_nodes = []
   for i, it in enumerate(s.ops_items):
    nn = Node(f'ops{i}', it[0], it[1], it[2] if len(it) > 2 else None, 'ops', 'bottom')
    cx = s.ops_rect.x + m0 + i * step if k > 1 else s.ops_rect.cx
    nn.rect = R(round(cx - 20), s.ops_rect.y + 45, 40, 40)
    s.nodes[nn.id] = nn
    s.ops_nodes.append(nn.id)
   bottom = s.ops_rect.b
  else:
   s.ops_rect = None
  s.cloud_rect = R(250, 40, right + 35 - 250, bottom + 30 - 40)
  for side, x in (('in', 20), ('out', s.cloud_rect.r + 35)):
   for b in s.actor_boxes[side]:
    for nid, align, yy in b['nodes']:
     n = s.nodes[nid]
     sz = s.ICON[n.size]
     cy = s.nodes[align].rect.cy if align else yy
     n.rect = R(x + 105 - sz / 2, round(cy - sz / 2), sz, sz)
    tops = [min(s.nodes[i].rect.y, s.nodes[i].label_rect().y) for i, _, _ in b['nodes']]
    bots = [max(s.nodes[i].rect.b, s.nodes[i].label_rect().b) for i, _, _ in b['nodes']]
    b['rect'] = R(x, min(tops) - 50, 210, max(bots) + 25 - (min(tops) - 50))
  for sg in s.subgroups:
   rs = []
   for i in sg['nodes']:
    rs += [s.nodes[i].rect, s.nodes[i].label_rect()]
   p = sg['pad']
   x0, y0 = (min((r.x for r in rs)) - p, min((r.y for r in rs)) - p - 22)
   sg['rect'] = R(x0, y0, max((r.r for r in rs)) + p - x0, max((r.b for r in rs)) + p - y0)
  s.page_w = int(max(s.cloud_rect.r + (300 if s.actor_boxes['out'] else 40), 1200))
  s.page_h = int(s.cloud_rect.b + 90)

 def _obstacles(s):
  obs = []
  for n in s.nodes.values():
   obs.append((n.id, 'icon', n.rect.inflate(6)))
   obs.append((n.id, 'label', n.label_rect().inflate(3)))
  for g in s.groups.values():
   obs.append((g.id, 'title', g.header_rect()))
  for side in ('in', 'out'):
   for b in s.actor_boxes[side]:
    obs.append(('box', 'title', R(b['rect'].x + 4, b['rect'].y + 2, text_w(b['title'], 13) + 16, 26)))
  for sg in s.subgroups:
   obs.append(('sub', 'title', R(sg['rect'].x + 4, sg['rect'].y + 2, text_w(sg['title'], 12) + 12, 22)))
  for ib in s.inner:
   obs.append(('inner', 'title', R(ib['rect'].x + 4, ib['rect'].y + 2, text_w(ib['title'], 15) + 60, 30)))
  return obs

 def _ends(s, nid):
  if nid in s.nodes:
   n = s.nodes[nid]
   blocked = {'top': 'T', 'bottom': 'B', 'right': 'R', 'left': 'L'}[n.label]
   return (n.rect, [x for x in 'LRTB' if x != blocked], True)
  g = s.groups[nid]
  return (g.rect, list('LRTB'), False)

 @staticmethod
 def _port(r, side, f):
  return {'L': (r.x, r.y + f * r.h), 'R': (r.r, r.y + f * r.h), 'T': (r.x + f * r.w, r.y), 'B': (r.x + f * r.w, r.b)}[side]

 @staticmethod
 def _dir(side):
  return {'L': (-1, 0), 'R': (1, 0), 'T': (0, -1), 'B': (0, 1)}[side]

 def _candidates(s, p, sa, q, sb):
  STUB = 16
  da, db = (s._dir(sa), s._dir(sb))
  pa = (p[0] + da[0] * STUB, p[1] + da[1] * STUB)
  qb = (q[0] + db[0] * STUB, q[1] + db[1] * STUB)
  ha, hb = (sa in 'LR', sb in 'LR')
  out = []

  def near(chan, a, b, k=10):
   lo, hi = (min(a, b) - 160, max(a, b) + 160)
   mid = (a + b) / 2
   c = [v for v in chan if lo <= v <= hi]
   return sorted(c, key=lambda v: abs(v - mid))[:k]
  xs = sorted({round((pa[0] + qb[0]) / 2), round(pa[0]), round(qb[0])} | set(near(s._chan_x, pa[0], qb[0])))
  ys = sorted({round((pa[1] + qb[1]) / 2), round(pa[1]), round(qb[1])} | set(near(s._chan_y, pa[1], qb[1])))
  if ha and hb:
   if abs(p[1] - q[1]) < 0.5:
    out.append([p, q])
   for xm in xs:
    out.append([p, (xm, p[1]), (xm, q[1]), q])
  elif not ha and (not hb):
   if abs(p[0] - q[0]) < 0.5:
    out.append([p, q])
   for ym in ys:
    out.append([p, (p[0], ym), (q[0], ym), q])
  elif ha and (not hb):
   out.append([p, (q[0], p[1]), q])
   for xm in xs:
    for ym in ys:
     out.append([p, (xm, p[1]), (xm, ym), (q[0], ym), q])
  else:
   out.append([p, (p[0], q[1]), q])
   for ym in ys:
    for xm in xs:
     out.append([p, (p[0], ym), (xm, ym), (xm, q[1]), q])
  res = []
  for pts in out:
   pts = [pts[0]] + [pt for i, pt in enumerate(pts[1:-1], 1) if pt != pts[i - 1]] + [pts[-1]]
   clean = [pts[0]]
   for pt in pts[1:]:
    if pt != clean[-1]:
     clean.append(pt)
   ok = all((a[0] == b[0] or a[1] == b[1] for a, b in zip(clean, clean[1:])))
   if not ok or len(clean) < 2:
    continue
   f0, f1 = (clean[0], clean[1])
   if (f1[0] - f0[0]) * da[0] + (f1[1] - f0[1]) * da[1] < STUB - 0.5:
    continue
   l0, l1 = (clean[-2], clean[-1])
   if (l0[0] - l1[0]) * db[0] + (l0[1] - l1[1]) * db[1] < STUB - 0.5:
    continue
   res.append(clean)
  return res

 def _score(s, pts, a, b, obs, placed):
  segs = list(zip(pts, pts[1:]))
  length = sum((abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in segs))
  cost = length + 140 * (len(segs) - 1)
  hits = []
  for i, (p, q) in enumerate(segs):
   for oid, kind, r in obs:
    if kind == 'icon' and (oid == a and i == 0 or (oid == b and i == len(segs) - 1)):
     continue
    if kind == 'icon' and oid in (a, b) and (len(segs) == 1):
     continue
    if seg_hits_rect(p, q, r):
     cost += 5000
     hits.append(f'{oid}:{kind}')
   for g in s.groups.values():
    gr = g.rect
    if p[0] == q[0] and any((abs(p[0] - v) < 6 for v in (gr.x, gr.r))) and (min(p[1], q[1]) < gr.b) and (max(p[1], q[1]) > gr.y):
     cost += 400
    if p[1] == q[1] and any((abs(p[1] - v) < 6 for v in (gr.y, gr.b))) and (min(p[0], q[0]) < gr.r) and (max(p[0], q[0]) > gr.x):
     cost += 400
   for u, v in placed:
    if p[0] == q[0] and u[0] == v[0] and (abs(p[0] - u[0]) < 16):
     ov = min(max(p[1], q[1]), max(u[1], v[1])) - max(min(p[1], q[1]), min(u[1], v[1]))
     if ov > 1:
      cost += 900 if abs(p[0] - u[0]) < 4 else 500
    elif p[1] == q[1] and u[1] == v[1] and (abs(p[1] - u[1]) < 16):
     ov = min(max(p[0], q[0]), max(u[0], v[0])) - max(min(p[0], q[0]), min(u[0], v[0]))
     if ov > 1:
      cost += 900 if abs(p[1] - u[1]) < 4 else 500
    elif p[0] == q[0] and u[1] == v[1]:
     if min(u[0], v[0]) < p[0] < max(u[0], v[0]) and min(p[1], q[1]) < u[1] < max(p[1], q[1]):
      cost += 250
    elif p[1] == q[1] and u[0] == v[0]:
     if min(p[0], q[0]) < u[0] < max(p[0], q[0]) and min(u[1], v[1]) < p[1] < max(u[1], v[1]):
      cost += 250
  return (cost, hits)

 def route(s):
  obs = s._obstacles()
  xs, ys = (set(), set())
  for g in s.groups.values():
   xs |= {round(g.rect.x - 12), round(g.rect.r + 12)}
   ys |= {round(g.rect.y - 30), round(g.rect.b + 30)}
  for n in s.nodes.values():
   xs |= {round(n.rect.cx), round(n.rect.x - 40), round(n.rect.r + 40)}
   ys |= {round(n.rect.cy), round(n.rect.y - 50), round(n.rect.b + 50)}
  s._chan_x, s._chan_y = (sorted(xs), sorted(ys))
  placed, s.routes, s.problems = ([], [], [])
  order = sorted(range(len(s.edges)), key=lambda i: s.edges[i]['sides'] is None)
  for i in order:
   e = s.edges[i]
   ra, sides_a, node_a = s._ends(e['a'])
   rb, sides_b, node_b = s._ends(e['b'])
   if e['sides']:
    sides_a, sides_b = ([e['sides'][0]], [e['sides'][1]])
   best = None
   for fracs in (((0.5, 0.5),), ((0.5, 0.3), (0.5, 0.7), (0.3, 0.5), (0.7, 0.5), (0.3, 0.3), (0.7, 0.7), (0.3, 0.7), (0.7, 0.3))):
    if best is not None and best[0] - (abs(best[1][0][0] - best[1][-1][0]) + abs(best[1][0][1] - best[1][-1][1])) < 450:
     break
    for sa in sides_a:
     for sb in sides_b:
      for fa, fb in fracs:
       p, q = (s._port(ra, sa, fa), s._port(rb, sb, fb))
       if not node_b:
        if sb in 'LR' and rb.y + 40 < p[1] < rb.b - 10:
         fb = (p[1] - rb.y) / rb.h
         q = (q[0], p[1])
        elif sb in 'TB' and rb.x + 10 < p[0] < rb.r - 10:
         fb = (p[0] - rb.x) / rb.w
         q = (p[0], q[1])
       if not node_a:
        if sa in 'LR' and ra.y + 40 < q[1] < ra.b - 10:
         fa = (q[1] - ra.y) / ra.h
         p = (p[0], q[1])
        elif sa in 'TB' and ra.x + 10 < q[0] < ra.r - 10:
         fa = (q[0] - ra.x) / ra.w
         p = (q[0], p[1])
       for pts in s._candidates(p, sa, q, sb):
        lb = sum((abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in zip(pts, pts[1:]))) + 140 * (len(pts) - 2)
        if best is not None and lb >= best[0]:
         continue
        c, h = s._score(pts, e['a'], e['b'], obs, placed)
        c += 25 * ((fa != 0.5) + (fb != 0.5))
        if best is None or c < best[0]:
         best = (c, pts, sa, sb, fa, fb, h)
   if best is None:
    s.problems.append(f"edge {e['a']}->{e['b']}: no route")
    continue
   c, pts, sa, sb, fa, fb, h = best
   if h:
    s.problems.append(f"edge {e['a']}->{e['b']} crosses {sorted(set(h))}")
   placed += list(zip(pts, pts[1:]))
   e.update(pts=pts, sa=sa, sb=sb, fa=fa, fb=fb)
  s._place_labels(obs)

 def _place_labels(s, obs):
  taken, borders = ([], [])
  frames = [g.rect for g in s.groups.values()] + [b['rect'] for sd in ('in', 'out') for b in s.actor_boxes[sd]]
  frames += [s.cloud_rect] + [ib['rect'] for ib in s.inner] + ([s.ops_rect] if s.ops_rect else [])
  for f in frames:
   borders += [R(f.x - 2, f.y, 4, f.h), R(f.r - 2, f.y, 4, f.h), R(f.x, f.y - 2, f.w, 4), R(f.x, f.b - 2, f.w, 4)]
  for e in s.edges:
   e['lx'] = 0
   if not e.get('label') or 'pts' not in e:
    continue
   pts = e['pts']
   segs = list(zip(pts, pts[1:]))
   L = sum((abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in segs))
   w, h = (text_w(e['label'], 11) + 6, 16)
   best = None
   for t in sorted((k / 40 for k in range(3, 38)), key=lambda t: abs(t - 0.5)):
    d, pt = (t * L, None)
    for p, q in segs:
     sl = abs(p[0] - q[0]) + abs(p[1] - q[1])
     if d <= sl:
      f = d / sl if sl else 0
      pt = (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
      break
     d -= sl
    pt = pt or pts[-1]
    box = R(pt[0] - w / 2, pt[1] - h / 2, w, h)
    bad = 10 * sum((1 for _, k, r in obs if k in ('icon', 'label', 'title') and box.hits(r)))
    bad += 10 * sum((1 for r in taken if box.hits(r)))
    bad += sum((1 for r in borders if box.hits(r)))
    if best is None or bad < best[0]:
     best = (bad, t, box)
    if bad == 0:
     break
   bad, t, box = best
   if bad >= 10:
    s.problems.append(f"label '{e['label']}' on {e['a']}->{e['b']} overlaps something")
   e['lx'] = round(2 * t - 1, 3)
   e['lbox'] = box
   taken.append(box)

 def stats(s):
  """bends / crossings - use to compare layout variants (lower is tidier)."""
  segs = [(i, u, v) for i, e in enumerate(s.edges) if 'pts' in e for u, v in zip(e['pts'], e['pts'][1:])]
  bends = sum((len(e['pts']) - 2 for e in s.edges if 'pts' in e))
  cross = 0
  for a in range(len(segs)):
   for b in range(a + 1, len(segs)):
    (i, p, q), (j, u, v) = (segs[a], segs[b])
    if i == j:
     continue
    if p[0] == q[0] and u[1] == v[1] and (min(u[0], v[0]) < p[0] < max(u[0], v[0])) and (min(p[1], q[1]) < u[1] < max(p[1], q[1])):
     cross += 1
    elif p[1] == q[1] and u[0] == v[0] and (min(p[0], q[0]) < u[0] < max(p[0], q[0])) and (min(u[1], v[1]) < p[1] < max(u[1], v[1])):
     cross += 1
  return dict(edges=len(s.edges), bends=bends, crossings=cross)

 def validate(s):
  p = list(s.problems)
  items = [(n.id, n.rect) for n in s.nodes.values()] + [(n.id + ':label', n.label_rect()) for n in s.nodes.values()]
  for i in range(len(items)):
   for j in range(i + 1, len(items)):
    (a, ra), (b, rb) = (items[i], items[j])
    if a.split(':')[0] == b.split(':')[0]:
     continue
    if ra.hits(rb):
     p.append(f'overlap: {a} x {b}')
  for nid, gid in s.node_group.items():
   g, n = (s.groups[gid], s.nodes[nid])
   for nm, r in ((nid, n.rect), (nid + ':label', n.label_rect())):
    if not (r.x >= g.rect.x + 4 and r.r <= g.rect.r - 4 and (r.y >= g.rect.y + 34) and (r.b <= g.rect.b - 4)):
     p.append(f'{nm} spills outside group {gid} ({r} vs {g.rect})')
  if s.ops_rect:
   for nid in s.ops_nodes:
    lr = s.nodes[nid].label_rect()
    if lr.x < s.ops_rect.x + 2 or lr.r > s.ops_rect.r - 2 or lr.b > s.ops_rect.b - 2:
     p.append(f'ops label {s.nodes[nid].name} spills outside the band')
  for e in s.edges:
   if 'pts' in e:
    segs = list(zip(e['pts'], e['pts'][1:]))
    for f in s.edges:
     if f is e or 'pts' not in f or id(f) < id(e):
      continue
     for a1, a2 in segs:
      for b1, b2 in zip(f['pts'], f['pts'][1:]):
       if a1[0] == a2[0] and b1[0] == b2[0] and (abs(a1[0] - b1[0]) < 6):
        ov = min(max(a1[1], a2[1]), max(b1[1], b2[1])) - max(min(a1[1], a2[1]), min(b1[1], b2[1]))
       elif a1[1] == a2[1] and b1[1] == b2[1] and (abs(a1[1] - b1[1]) < 6):
        ov = min(max(a1[0], a2[0]), max(b1[0], b2[0])) - max(min(a1[0], a2[0]), min(b1[0], b2[0]))
       else:
        ov = 0
       if ov > 20:
        p.append(f"edges run on top of each other: {e['a']}->{e['b']} & {f['a']}->{f['b']}")
  gl = list(s.groups.values())
  for i in range(len(gl)):
   for j in range(i + 1, len(gl)):
    if gl[i].rect.hits(gl[j].rect):
     p.append(f'groups overlap: {gl[i].id} x {gl[j].id}')
  for side in ('in', 'out'):
   bx = s.actor_boxes[side]
   for i in range(len(bx)):
    for j in range(i + 1, len(bx)):
     if bx[i]['rect'].hits(bx[j]['rect']):
      p.append(f"actor boxes overlap: {bx[i]['title']} x {bx[j]['title']}")
  for ib in s.inner:
   for g in gl:
    if g.id not in ib['groups'] and g.rect.hits(ib['rect']):
     p.append(f"inner boundary '{ib['title']}' overlaps non-member group {g.id}")
  for sg in s.subgroups:
   for n in s.nodes.values():
    if n.id not in sg['nodes'] and n.rect.hits(sg['rect']):
     p.append(f"subgroup '{sg['title']}' overlaps node {n.id}")
  return p

 def _group_style(s, g):
  base = 'rounded=1;arcSize=2;whiteSpace=wrap;html=1;strokeWidth=2;verticalAlign=top;align=left;spacingLeft=44;spacingTop=5;fontStyle=1;fontSize=13;fontFamily=Helvetica;'
  if g.tone:
   f, st, fc = TONES[g.tone]
   base += f'fillColor={f};strokeColor={st};fontColor={fc};'
  else:
   base += 'fillColor=none;strokeColor=#000000;fontColor=#000000;dashed=1;dashPattern=1 4;'
  if g.phase:
   base += 'dashed=1;dashPattern=8 6;strokeWidth=1.5;'
   if not g.tone:
    base += 'strokeColor=#666666;fontColor=#333333;'
  return base

 def _boundary_cells(s):
  r, c = (s.cloud_rect, s.cloud)
  cells = []
  lbl = s.boundary_label
  if c == 'aws':
   cells.append(('cloud', lbl or 'AWS Cloud', 'sketch=0;outlineConnect=0;html=1;whiteSpace=wrap;fontSize=15;fontStyle=1;container=0;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;strokeWidth=2.5;fillColor=none;verticalAlign=top;align=left;spacingLeft=40;spacingTop=2;fontColor=#232F3E;dashed=0;fontFamily=Helvetica;', r))
   return cells
  spec = {'azure': (lbl or 'Microsoft Azure', '#000000', '#00A3E0', 'shape=mxgraph.azure.cloud;fillColor=#00BEF2;strokeColor=none;', 36, 24), 'gcp': (lbl or 'Google Cloud', '#4285F4', '#4285F4', None, 28, 28), 'databricks': (lbl or 'Databricks Data Intelligence Platform', '#FF3621', '#FF3621', icon_style('logo.databricks', c), 28, 28), 'snowflake': (lbl or 'Snowflake AI Data Cloud', '#29B5E8', '#29B5E8', None, 28, 28), 'onprem': (lbl or 'On-premises', '#7D8998', '#232F3E', icon_style('aws.datacenter', c), 28, 28)}[c]
  title, stroke, fcol, ist, iw, ih = spec
  if ist is None:
   try:
    ist = icon_style('logo.' + {'gcp': 'googlecloud', 'snowflake': 'snowflake'}[c], c)
   except KeyError:
    ist = 'ellipse;fillColor=%s;strokeColor=none;' % stroke
  cells.append(('cloud', title, f'rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor={stroke};strokeWidth=2.5;verticalAlign=top;align=left;spacingLeft=48;spacingTop=4;fontStyle=1;fontSize=15;fontColor={fcol};fontFamily=Helvetica;', r))
  cells.append(('cloud_icon', '', ist + 'html=1;', R(r.x + 10, r.y + 6, iw, ih)))
  return cells

 def to_xml(s):
  cells = []

  def v(cid, val, style, r):
   cells.append(f'<mxCell id="{cid}" value={sx.quoteattr(val)} style={sx.quoteattr(style)} parent="1" vertex="1"><mxGeometry x="{r.x:.0f}" y="{r.y:.0f}" width="{r.w:.0f}" height="{r.h:.0f}" as="geometry"/></mxCell>')
  if s.title:
   v('page_title', esc(s.title), 'text;html=1;align=left;verticalAlign=middle;fontSize=22;fontStyle=1;fontColor=#000000;fontFamily=Helvetica;', R(250, -10, 1600, 40))
  for cid, val, st, r in s._boundary_cells():
   v(cid, esc(val), st, r)
  for i, ib in enumerate(s.inner):
   col = ib['color'] or ('#0A5CAD' if ib['kind'] == 'vnet' else '#FF3621')
   fill = '#FAFCFF' if ib['kind'] == 'vnet' else 'none'
   sp = 48 if ib['logo'] else 14
   v(f'inner{i}', esc(ib['title']), f'rounded=1;arcSize=1;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={col};strokeWidth=2;verticalAlign=top;align=left;spacingLeft={sp};spacingTop=4;fontStyle=1;fontSize=14;fontColor={col};fontFamily=Helvetica;', ib['rect'])
   if ib['logo']:
    v(f'inner{i}_icon', '', icon_style(ib['logo'], s.cloud) + 'html=1;', R(ib['rect'].x + 10, ib['rect'].y + 6, 26, 26))
  for side in ('in', 'out'):
   for j, b in enumerate(s.actor_boxes[side]):
    v(f'{side}_box{j}', esc(b['title']), 'rounded=1;arcSize=2;whiteSpace=wrap;html=1;fillColor=none;strokeWidth=1.5;dashed=1;verticalAlign=top;align=left;spacingLeft=12;spacingTop=5;fontStyle=1;fontSize=13;fontFamily=Helvetica;', b['rect'])
  for g in s.groups.values():
   v(g.id, esc(g.title), s._group_style(g), g.rect)
   v(g.id + '_b', str(g.num), 'ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#000000;strokeColor=none;fontColor=#FFFFFF;fontStyle=1;fontSize=14;fontFamily=Helvetica;', R(g.rect.x + 10, g.rect.y + 7, 26, 26))
  for k, sg in enumerate(s.subgroups):
   v(f'sub{k}', esc(sg['title']), f"rounded=1;arcSize=2;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#000000;dashed=1;strokeWidth=1.5;verticalAlign=top;align=left;spacingLeft=10;spacingTop=4;fontStyle=1;fontSize=12;fontColor={sg['color']};fontFamily=Helvetica;", sg['rect'])
  if s.ops_rect:
   st = 'rounded=1;arcSize=2;whiteSpace=wrap;html=1;strokeWidth=2;verticalAlign=top;align=left;spacingLeft=12;spacingTop=5;fontStyle=1;fontSize=13;fontFamily=Helvetica;'
   st += 'fillColor=#F7F9FA;strokeColor=#455A64;fontColor=#455A64;' if s.theme == 'tinted' else 'fillColor=none;strokeColor=#000000;dashed=1;dashPattern=1 4;'
   v('ops', 'Security &amp; Operations', st, s.ops_rect)
  for n in s.nodes.values():
   lab = {'top': 'verticalLabelPosition=top;verticalAlign=bottom;align=center;', 'bottom': 'verticalLabelPosition=bottom;verticalAlign=top;align=center;', 'right': 'labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=2;', 'left': 'labelPosition=left;verticalLabelPosition=middle;align=right;verticalAlign=middle;spacingRight=2;'}[n.label]
   st = icon_style(n.icon, s.cloud) + lab + f"html=1;fontSize={(11 if n.size == 'ops' else 12)};fontStyle=1;fontColor=#232F3E;labelBackgroundColor=none;fontFamily=Helvetica;"
   v(n.id, n.value(), st, n.rect)
  for i, e in enumerate(s.edges):
   if 'pts' not in e:
    continue
   ra, _, _ = s._ends(e['a'])
   rb, _, _ = s._ends(e['b'])
   fx = lambda side, f: (0, f) if side == 'L' else (1, f) if side == 'R' else (f, 0) if side == 'T' else (f, 1)
   ex, ey = (round(v, 4) for v in fx(e['sa'], e['fa']))
   nx, ny = (round(v, 4) for v in fx(e['sb'], e['fb']))
   st = f'endArrow=classic;endFill=1;html=1;rounded=0;strokeWidth=1.8;strokeColor={INK};fontSize=11;fontStyle=1;fontColor=#232F3E;labelBackgroundColor=#FFFFFF;edgeStyle=orthogonalEdgeStyle;fontFamily=Helvetica;exitX={ex};exitY={ey};exitDx=0;exitDy=0;exitPerimeter=0;entryX={nx};entryY={ny};entryDx=0;entryDy=0;entryPerimeter=0;'
   if e['both']:
    st += 'startArrow=classic;startFill=1;'
   if e['dashed']:
    st += 'dashed=1;dashPattern=8 6;'
   wp = ''.join((f'<mxPoint x="{x:.0f}" y="{y:.0f}"/>' for x, y in e['pts'][1:-1]))
   wp = f'<Array as="points">{wp}</Array>' if wp else ''
   cells.append(f'''<mxCell id="e{i}" value={sx.quoteattr(esc(e['label']))} style={sx.quoteattr(st)} parent="1" source="{e['a']}" target="{e['b']}" edge="1"><mxGeometry x="{e['lx']}" relative="1" as="geometry">{wp}</mxGeometry></mxCell>''')
  ly = s.cloud_rect.b + 15
  if s.legend_flow:
   txt = '<b>' + esc(s.legend_flow) + (f'   |   - - ► dashed = {esc(s.legend_dashed)}' if s.legend_dashed else '') + '</b>'
   v('legend', txt, 'text;html=1;whiteSpace=wrap;align=left;verticalAlign=top;fontSize=14;fontColor=#000000;fontFamily=Helvetica;', R(250, ly, s.cloud_rect.w + 250, 48))
  elif s.legend_items:
   per_col = math.ceil(len(s.legend_items) / 2)
   for k, (num, txt) in enumerate(s.legend_items):
    cx, cy = (260 + k // per_col * 620, ly + 6 + k % per_col * 36)
    v(f'lg{k}', str(num), 'ellipse;whiteSpace=wrap;html=1;fillColor=#000000;strokeColor=none;fontColor=#FFFFFF;fontStyle=1;fontSize=12;fontFamily=Helvetica;', R(cx, cy, 26, 26))
    v(f'lgt{k}', esc(txt), 'text;html=1;align=left;verticalAlign=middle;fontSize=14;fontStyle=1;fontColor=#000000;fontFamily=Helvetica;', R(cx + 34, cy - 1, 560, 28))
   if s.legend_dashed:
    v('lg_dash', f'- - ► dashed arrow = {esc(s.legend_dashed)}', 'text;html=1;align=left;verticalAlign=middle;fontSize=14;fontStyle=1;fontColor=#000000;fontFamily=Helvetica;', R(260 + 2 * 620, ly + 5, 560, 28))
  body = ''.join(cells)
  did = re.sub('[^a-z0-9]+', '-', s.name.lower())[:40]
  return f'<diagram id="{did}" name={sx.quoteattr(s.name)}><mxGraphModel dx="1800" dy="1300" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{s.page_w}" pageHeight="{s.page_h}" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>{body}</root></mxGraphModel></diagram>'

 def build(s, path=None, preview=None):
  """Lay out, route, validate. Writes a single-page .drawio when path is given."""
  s.layout()
  s.route()
  probs = s.validate()
  if path:
   save_pages(path, [s])
  if preview:
   s.preview(preview)
  return probs

 def preview(s, path, scale=0.75):
  """Layout preview PNG (boxes, icon placeholders, labels, routed edges) for overlap checks."""
  from PIL import Image, ImageDraw, ImageFont
  F = '/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
  fb = lambda z: ImageFont.truetype(F % '-Bold', max(8, int(z * scale)))
  fr = lambda z: ImageFont.truetype(F % '', max(7, int(z * scale)))
  ox, oy = (0, 60)
  W, H = (int((s.page_w + 40) * scale), int((s.page_h + oy + 20) * scale))
  im = Image.new('RGB', (W, H), 'white')
  d = ImageDraw.Draw(im)
  T = lambda x, y: ((x + ox) * scale, (y + oy) * scale)

  def rect(r, col, w=2, dash=False, fill=None):
   a, b = (T(r.x, r.y), T(r.r, r.b))
   if fill:
    d.rectangle([a, b], fill=fill)
   if not dash:
    d.rectangle([a, b], outline=col, width=w)
   else:
    for x1, y1, x2, y2 in ((r.x, r.y, r.r, r.y), (r.r, r.y, r.r, r.b), (r.x, r.b, r.r, r.b), (r.x, r.y, r.x, r.b)):
     L = abs(x2 - x1) + abs(y2 - y1)
     k = 0
     while k < L:
      e = min(k + 6, L)
      fx = lambda t: (x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L)
      d.line([T(*fx(k)), T(*fx(e))], fill=col, width=w)
      k += 12
  rect(s.cloud_rect, '#232F3E', 3)
  d.text(T(s.cloud_rect.x + 45, s.cloud_rect.y + 6), s.boundary_label or s.cloud.upper(), fill='#232F3E', font=fb(15))
  for ib in s.inner:
   rect(ib['rect'], '#0A5CAD', 2)
   d.text(T(ib['rect'].x + 14, ib['rect'].y + 6), ib['title'], fill='#0A5CAD', font=fb(14))
  for side in ('in', 'out'):
   for b in s.actor_boxes[side]:
    rect(b['rect'], '#444', 1, dash=True)
    d.text(T(b['rect'].x + 12, b['rect'].y + 6), b['title'], fill='black', font=fb(13))
  for g in s.groups.values():
   fill = TONES[g.tone][0] if g.tone else None
   rect(g.rect, TONES[g.tone][1] if g.tone else '#555', 2, dash=not g.tone, fill=fill)
   a = T(g.rect.x + 10, g.rect.y + 7)
   d.ellipse([a, (a[0] + 26 * scale, a[1] + 26 * scale)], fill='black')
   d.text((a[0] + 8 * scale, a[1] + 4 * scale), str(g.num), fill='white', font=fb(14))
   d.text(T(g.rect.x + 44, g.rect.y + 9), g.title, fill='black', font=fb(13))
  for sg in s.subgroups:
   rect(sg['rect'], '#6A1B9A', 1, dash=True)
   d.text(T(sg['rect'].x + 10, sg['rect'].y + 5), sg['title'], fill='#6A1B9A', font=fb(12))
  if s.ops_rect:
   rect(s.ops_rect, '#455A64', 2, dash=True)
   d.text(T(s.ops_rect.x + 12, s.ops_rect.y + 7), 'Security & Operations', fill='#455A64', font=fb(13))
  for e in s.edges:
   if 'pts' not in e:
    continue
   pts = [T(*p) for p in e['pts']]
   col = '#C62828' if any((f"{e['a']}->{e['b']}" in q for q in s.problems)) else '#2B2B2B'
   if e['dashed']:
    for p, q in zip(pts, pts[1:]):
     L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1
     k = 0
     while k < L:
      e2 = min(k + 6, L)
      d.line([(p[0] + (q[0] - p[0]) * k / L, p[1] + (q[1] - p[1]) * k / L), (p[0] + (q[0] - p[0]) * e2 / L, p[1] + (q[1] - p[1]) * e2 / L)], fill=col, width=2)
      k += 10
   else:
    d.line(pts, fill=col, width=2)

   def head(p, q):
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    z = 9 * scale
    d.polygon([q, (q[0] - z * math.cos(ang - 0.4), q[1] - z * math.sin(ang - 0.4)), (q[0] - z * math.cos(ang + 0.4), q[1] - z * math.sin(ang + 0.4))], fill=col)
   head(pts[-2], pts[-1])
   if e['both']:
    head(pts[1], pts[0])
  for n in s.nodes.values():
   col = '#7AA116'
   a, b = (T(n.rect.x, n.rect.y), T(n.rect.r, n.rect.b))
   d.rounded_rectangle([a, b], radius=4, fill='#E8EEF5', outline='#5B6B7F', width=2)
   d.text((a[0] + 3, a[1] + (b[1] - a[1]) / 2 - 5), icon_short(n.icon), fill='#33475B', font=fr(9))
   lr = n.label_rect()
   yy = lr.y
   al = (lambda wd: lr.x + 2) if n.label == 'right' else (lambda wd: lr.r - wd) if n.label == 'left' else lambda wd: lr.cx - wd / 2 + 2
   d.text(T(al(text_w(n.name, 12)), yy), n.name, fill='#232F3E', font=fb(12))
   subs = n.sub if isinstance(n.sub, list) else [n.sub] if n.sub else []
   for k, sline in enumerate(subs):
    d.text(T(al(text_w(sline, 10, False)), yy + 16 + 13 * k), sline, fill=SUBCLR, font=fr(10))
  for e in s.edges:
   if e.get('lbox'):
    bx = e['lbox']
    d.rectangle([T(bx.x, bx.y), T(bx.r, bx.b)], fill='white')
    d.text(T(bx.x + 3, bx.y + 2), e['label'], fill='#232F3E', font=fb(11))
  ly = s.cloud_rect.b + 15
  if s.legend_flow:
   d.text(T(250, ly), s.legend_flow[:260], fill='black', font=fb(13))
  for k, (num, txt) in enumerate(s.legend_items):
   per = math.ceil(len(s.legend_items) / 2)
   d.text(T(260 + k // per * 620, ly + 6 + k % per * 36), f'({num}) {txt}', fill='black', font=fb(13))
  im.save(path)
  return path

def save_pages(path, diagrams):
 """Write several built Diagrams as pages of ONE .drawio file (e.g. Phase 1 / Phase 2 / All phases)."""
 import xml.etree.ElementTree as ET
 xml = '<mxfile host="Electron" version="29.0.3">' + ''.join((d.to_xml() for d in diagrams)) + '</mxfile>'
 root = ET.fromstring(xml)
 for dg in root.iter('diagram'):
  ids = [c.get('id') for c in dg.iter('mxCell')]
  assert len(ids) == len(set(ids)), f"duplicate ids on page {dg.get('name')}"
  for c in dg.iter('mxCell'):
   for k in ('source', 'target'):
    assert c.get(k) is None or c.get(k) in ids, f"edge {c.get('id')} -> missing {c.get(k)}"
 open(path, 'w').write(xml)
 return path
