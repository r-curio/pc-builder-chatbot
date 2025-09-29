import chromadb
import pandas as pd
import os
from tqdm import tqdm
from utils import extract_metadata, create_semantic_text

def setup_chromadb():
    """Initialize ChromaDB with default embedding function."""
    persistent_path = os.path.join(os.getcwd(), "chroma_db")
    os.makedirs(persistent_path, exist_ok=True)

    chroma_client = chromadb.PersistentClient(path=persistent_path)

    collection = chroma_client.get_or_create_collection(
        name="pc_parts"
    )
    
    print("ChromaDB initialized with default embedding function")
    return collection


def process_csv(collection, file_path):
    """Process a CSV file and add documents to ChromaDB."""
    # Extract the file name without extension
    category = file_path.split('/')[-1].split('.')[0]

    df = pd.read_csv(file_path)
    # Skip header row
    df = df.iloc[1:]

    texts = []
    metadatas = []
    ids = []

    print(f"Processing {len(df)} records for {category}...")
    
    for idx, row in tqdm(df.iterrows(), total=df.shape[0], desc=f"Processing {category}"):
        # Create semantic text
        semantic_text = create_semantic_text(row, category)
        texts.append(semantic_text)

        # Extract metadata
        metadata = extract_metadata(row, category)
        metadatas.append(metadata)

        ids.append(f"{category}_{idx}")
    
    if len(texts) > 5000:
        for i in range(0, len(texts), 500):
            collection.upsert(
                documents=texts[i:i+500],
                metadatas=metadatas[i:i+500],
                ids=ids[i:i+500]
            )
    else:
        collection.upsert(
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )



def main():
    """Main function to process all CSV files."""
    # Setup ChromaDB
    collection = setup_chromadb()
    if not collection:
        return

    # Find CSV files
    csv_files = [f for f in os.listdir('data') if f.endswith('.csv')]
    print(f"Found {len(csv_files)} CSV files to process")
    
    if not csv_files:
        print("No CSV files found in 'data' directory")
        return
    
    # Process each CSV file
    for file in csv_files:
        print(f"\nStarting to process {file}...")
        process_csv(collection, os.path.join('data', file))
        print(f"Completed processing {file}")
    
    print("\nAll files processed successfully!")
    
    

if __name__ == "__main__":
    main()
