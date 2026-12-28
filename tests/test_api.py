"""آزمون مسیر کامل API تا توابع انتخاب‌شده و فایل‌های رابط."""
import pytest
from backend.app import app, ALGORITHMS


@pytest.fixture
def client(implementations,monkeypatch):
    monkeypatch.setitem(ALGORITHMS,'fermat',implementations[0].fermat_test)
    monkeypatch.setitem(ALGORITHMS,'miller_rabin',implementations[1].miller_rabin_test)
    return app.test_client()


def test_health_and_assets(client):
    assert client.get('/api/health').json['status'] == 'ok'
    page = client.get('/')
    assert page.status_code == 200 and 'dir="rtl"' in page.text
    for path in ['/static/app.js','/static/style.css']:
        assert client.get(path).status_code == 200
    assert '/api/compare' in client.get('/static/app.js').text


def test_compare(client):
    response = client.post('/api/compare',json={'n':'97','k':4,'seed':'42'})
    assert response.status_code == 200
    results = response.json['results']
    assert len(results) == 2
    for result in results:
        assert result['status'] == 'probably_prime'
        assert result['executed_rounds'] == 4
        assert result['error_bound'] is None
        assert result['elapsed_ms'] >= 0
        assert result['steps']
    assert results[0]['bases'] == results[1]['bases']


def test_large_integer(client):
    n = str(10**100)
    response = client.post('/api/test',json={'n':n,'k':2})
    assert response.status_code == 200 and response.json['n'] == n
    assert response.json['status'] == 'composite'


def test_bound(client):
    result = client.post('/api/test',json={'n':'97','k':3}).json
    assert result['error_bound'] == '4^(-3)'
    result = client.post('/api/test',json={'n':'97','algorithm':'fermat'}).json
    assert result['error_bound'] is None


@pytest.mark.parametrize('n,status',[('-1','not_prime'),('0','not_prime'),('1','not_prime'),('2','prime'),('4','composite')])
def test_classification(client,n,status):
    result = client.post('/api/test',json={'n':n}).json
    assert result['status'] == status
    assert result['executed_rounds'] == 0
    assert result['error_bound'] is None


@pytest.mark.parametrize('payload',[{},[],{'n':True},{'n':'1e9'},{'n':'9'*151},{'n':'17','k':0},{'n':'17','k':41},{'n':'17','k':True},{'n':'17','seed':False},{'n':'17','algorithm':[]},{'n':'17','algorithm':'unknown'}])
def test_bad_inputs(client,payload):
    response = client.post('/api/test',json=payload)
    assert response.status_code == 400 and response.json['error']


def test_protocol_errors(client):
    assert client.post('/api/test',data='{',content_type='application/json').status_code == 400
    assert client.post('/api/test',data='x').status_code == 415
    assert client.post('/api/test',data='x'*9000,content_type='application/json').status_code == 413
    assert client.get('/api/test').status_code == 405
    assert client.get('/missing').status_code == 404


def test_unfinished_message(client,monkeypatch):
    def unfinished(*args,**kwargs):
        raise NotImplementedError
    monkeypatch.setitem(ALGORITHMS,'fermat',unfinished)
    response = client.post('/api/test',json={'n':'17','algorithm':'fermat'})
    assert response.status_code == 501 and 'دانشجو' in response.json['error']
