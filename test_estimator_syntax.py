import py_compile

def test_estimator_compiles():
    py_compile.compile('estimator.py', doraise=True)
