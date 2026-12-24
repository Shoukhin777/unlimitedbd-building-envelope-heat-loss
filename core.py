def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'delta_t', 'surfaces'}: raise ValueError("fields")
    surfaces = data['surfaces']
    delta_t = data['delta_t']
    if any(min(a,u)<0 for a,u in surfaces): raise ValueError('surface')
    return {'watts':sum(a*u for a,u in surfaces)*abs(delta_t)}
