import pandas as pd
import re

# Load the data
df = pd.read_csv('../Data/documentation_objections.csv')

# Define cluster categories and their keywords
# Order matters - more specific keywords should be checked first
clusters_keywords = {
    'missing_passport': [
        'passport',
    ],
    'bank_statement': [
        'bank statement', 'bank account', 'account statement', 'financial statement',
        'bank', 'balance', 'transaction', 'aba', 'account', 'money'
    ],
    'patent': [
        'patent card', 'patent',
    ],
    'work_permit': [
        'work permit', 'employment permit', 'cambodia work permit'
    ],
    'visa_extension': [
        'visa extension', 'hong kong visa', 'cambodia visa', 'visa', 'entry permit'
    ],
    'marriage_certificate': [
        'marriage certificate', 'marriage', 'wedding', 'family book', 'invitation',
        'invite'
    ],
    'employment_letter': [
        'employment letter', 'source of income letter', 'company papers',
        'employment', 'company document', 'work documents', 'work letter',
        'employment documents', 'company', 'letter'
    ],
    'fixed_deposit': [
        'fixed deposit', 'deposit', 'savings'
    ]
}

def classify_objection(text):
    """
    Classify objection text into one of the 8 categories based on keywords.
    Returns the cluster name with the most keyword matches.
    """
    text_lower = text.lower()
    
    # Count keyword matches for each cluster
    cluster_scores = {}
    
    for cluster, keywords in clusters_keywords.items():
        score = 0
        matched_keywords = []
        
        for keyword in keywords:
            if keyword in text_lower:
                # Give more weight to longer/more specific keywords
                score += len(keyword)
                matched_keywords.append(keyword)
        
        cluster_scores[cluster] = (score, len(matched_keywords))
    
    # Find cluster with highest score (prioritize by total score, then by number of matches)
    best_cluster = max(cluster_scores, key=lambda x: (cluster_scores[x][0], cluster_scores[x][1]))
    best_score, best_count = cluster_scores[best_cluster]
    
    # If no keywords matched, classify as unclassified
    if best_score == 0:
        return 'unclassified'
    
    return best_cluster

# Apply classification
df['Cluster'] = df['Quote (English)'].apply(classify_objection)

# Display cluster distribution
print("Cluster Distribution:")
print("=" * 60)
print(df['Cluster'].value_counts().sort_values(ascending=False))
print("\n")

# Display sample for each cluster
print("Samples from each cluster:")
print("=" * 60)
for cluster in sorted(df['Cluster'].unique()):
    count = len(df[df['Cluster'] == cluster])
    print(f"\n{cluster.upper()} (Count: {count})")
    print("-" * 60)
    samples = df[df['Cluster'] == cluster]['Quote (English)'].head(3).values
    for i, sample in enumerate(samples, 1):
        print(f"{i}. {sample[:100]}...")

# Save the clustered data
output_file = '../Data/documentation_objections_clustered.csv'
df.to_csv(output_file, index=False)
print(f"\n\nClustered data saved to: {output_file}")
print(f"Total records: {len(df)}")
print(f"Total clusters: {len(df['Cluster'].unique())}")
