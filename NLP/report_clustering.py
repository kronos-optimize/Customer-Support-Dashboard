import pandas as pd

df = pd.read_csv('Data/documentation_objections_clustered.csv')

print('DOCUMENTATION OBJECTIONS CLUSTERING SUMMARY')
print('=' * 80)
print(f'Total Records: {len(df)}')
print(f'Total Clusters: {len(df["Cluster"].unique())}')
print()

print('CLUSTER DISTRIBUTION:')
print('-' * 80)
cluster_counts = df['Cluster'].value_counts().sort_values(ascending=False)
for cluster, count in cluster_counts.items():
    percentage = (count / len(df)) * 100
    print(f'{cluster:25s}: {count:4d} records ({percentage:5.1f}%)')

print()
print('SAMPLE RECORDS FROM EACH CLUSTER:')
print('=' * 80)

for cluster in sorted(df['Cluster'].unique()):
    count = len(df[df['Cluster'] == cluster])
    print(f'\n{cluster.upper()} - {count} records:')
    print('-' * 80)
    samples = df[df['Cluster'] == cluster]['Quote (English)'].head(2).values
    for i, sample in enumerate(samples, 1):
        if len(sample) > 75:
            print(f'{i}. {sample[:75]}...')
        else:
            print(f'{i}. {sample}')
