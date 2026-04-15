import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

d = [
['Bread','Milk'],
['Bread','Diaper','Beer','Eggs'],
['Milk','Diaper','Beer','Coke'],
['Bread','Milk','Diaper','Beer'],
['Bread','Milk','Diaper','Coke']
]

df = pd.DataFrame({'Items':d})

print(df)

df = df.dropna()

te = TransactionEncoder()
te_d = te.fit(d).transform(d)

df1 = pd.DataFrame(te_d, columns=te.columns_)

f = apriori(df1, min_support=0.4, use_colnames=True)
print(f)

r = association_rules(f, metric="confidence", min_threshold=0.7)
print(r)