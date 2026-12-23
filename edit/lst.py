import json;w={x['i']:round(x['s']*30) for x in json.load(open('tl_full.json'))['words']}
print(','.join(map(str,[0,w[262]+8,w[66]+6,w[102]+4,w[167]+9,w[191],w[200]+6,w[204]+3,w[212]+6,w[225]+5,w[230],w[266]+9,w[278]+9,w[293]+5,w[296]+8,w[305],w[331]+8,w[335]+9,w[349]+8,w[401]+9,3150])))
