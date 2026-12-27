"""Does the dot move the way NASA says Eris moved?  python3 check.py [index.html]
Reads the measured places out of the page, asks NASA's Horizons service where Eris was at the same moments, seen from the
same observatory, and prints both movements. Python 3 only, one public request, no key."""
import datetime as d, json, math, sys, urllib.parse, urllib.request
s = open(sys.argv[1] if len(sys.argv) > 1 else 'index.html', encoding='utf-8').read()
D = json.JSONDecoder().raw_decode(s[s.rfind('{', 0, s.find('"eris"')):])[0]
ARC = float(s.split('ARC=')[1].split(';')[0])
WORLD, PLACE, HALF_EXPOSURE = "136199;", "809@399", 40          # Eris; the La Silla observatory; seconds
def day(photo):                                                  # the middle of one exposure, as a Julian date
    t = d.datetime.fromisoformat(photo.split('.', 1)[1]) + d.timedelta(seconds=HALF_EXPOSURE)
    return (t - d.datetime(2000, 1, 1, 12)).total_seconds() / 86400 + 2451545
q = dict(format='text', COMMAND=f"'{WORLD}'", OBJ_DATA='NO', MAKE_EPHEM='YES', EPHEM_TYPE='OBSERVER', CENTER=f"'{PLACE}'",
         TLIST=' '.join(f"'{day(p):.6f}'" for p in D['id']), QUANTITIES="'1'", ANG_FORMAT='DEG', EXTRA_PREC='YES', CSV_FORMAT='YES')
r = urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q), timeout=30).read().decode()
sky = [tuple(map(float, l.split(',')[-3:-1])) for l in r[r.find('$$SOE') + 5:r.find('$$EOE')].splitlines() if l.strip()]
(ra, dec), (x, y) = sky[0], D['eris'][0]
print('arcseconds moved since photo 1     page: east, north     NASA: east, north     apart')
for i, ((a, b), (u, v)) in enumerate(zip(sky, D['eris']), 1):
    n = ((a - ra) * 3600 * math.cos(math.radians(dec)), (b - dec) * 3600); p = (-(u - x) * ARC, -(v - y) * ARC)
    print(f'photo {i}  {D["when"][i-1]:24} {p[0]:9.2f} {p[1]:8.2f} {n[0]:12.2f} {n[1]:8.2f} {math.dist(p, n):10.2f}')
