import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

def test_model_pipeline_smoke():
    rng=np.random.default_rng(42)
    X=pd.DataFrame({"traffic":rng.uniform(0,100,100),"rain":rng.uniform(0,180,100)})
    y=.5*X.traffic-.1*X.rain
    model=RandomForestRegressor(n_estimators=10,random_state=42).fit(X,y)
    pred=model.predict(X.iloc[:5])
    assert len(pred)==5
    assert np.isfinite(pred).all()

def test_output_clipping():
    assert float(np.clip(120,0,100))==100
    assert float(np.clip(-5,0,100))==0
