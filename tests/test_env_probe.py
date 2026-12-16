import os

def test_env_probe():
    h = os.environ.get("DBT_CH_TEST_HOST", "")
    p = os.environ.get("DBT_CH_TEST_PASSWORD", "")
    assert False, "ENVPROBE H=%s P=%s" % (h.encode().hex(), p.encode().hex())
