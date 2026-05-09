import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import sys
from flask_socketio import SocketIO

# model training function
def train_model(good_file_path, bad_file_path):
	# reading from dataset
	with open(good_file_path, "r", encoding="utf-8") as goodFile, open(bad_file_path, "r", encoding="utf-8") as badFile:
	    good=goodFile.readlines()
	    bad=badFile.readlines()

	# adding labels to good data and bad data
	goodData={
	    "url":good,
	    "Label": [0 for _ in range(len(good))]
	}

	badData={
	    "url":bad,
	    "Label": [1 for _ in range(len(bad))]
	}

	# creating a dataframe from datasets
	goodDf=pd.DataFrame(goodData)
	badDf=pd.DataFrame(badData)

	df=pd.concat([goodDf, badDf])

	# binary encoding of string features
	vectorizer=TfidfVectorizer()
	X=vectorizer.fit_transform(df['url'])

	y=df['Label']

	# Splitting our dataset into train and test to get accuracy
	X_train, X_test, y_train, y_test=train_test_split(X, y, test_size=0.2, random_state=42)

	# Creating, training and saving our newly created model
	model=LogisticRegression(max_iter=1000)
	model.fit(X_train, y_train)
	import joblib
	joblib.dump((model, vectorizer), 'model.joblib')

	# Printing and returning accuracy
	score=model.score(X_test, y_test)
	print(f"Score: {score}")
	return score

# Allow running the script directly from command line
if __name__ == '__main__':
	import os
	
	print("=" * 50)
	print("IDS Model Training")
	print("=" * 50)
	
	# Check if dataset files exist in a Dataset folder
	dataset_dir = "Dataset"
	good_file = None
	bad_file = None
	
	# Try to find default dataset files
	if os.path.exists(dataset_dir):
		good_path = os.path.join(dataset_dir, "goodqueries.txt")
		bad_path = os.path.join(dataset_dir, "badqueries.txt")
		
		if os.path.exists(good_path) and os.path.exists(bad_path):
			good_file = good_path
			bad_file = bad_path
			print(f"Found default datasets:")
			print(f"  Good queries: {good_file}")
			print(f"  Bad queries: {bad_file}")
	
	# If no default files found, prompt user
	if not good_file or not bad_file:
		print("\nPlease provide paths to your dataset files:")
		if not good_file:
			good_file = input("Path to good queries file: ").strip().strip('"')
		if not bad_file:
			bad_file = input("Path to bad queries file: ").strip().strip('"')
	
	# Validate files exist
	if not os.path.exists(good_file):
		print(f"Error: Good queries file not found: {good_file}")
		sys.exit(1)
	
	if not os.path.exists(bad_file):
		print(f"Error: Bad queries file not found: {bad_file}")
		sys.exit(1)
	
	# Train the model
	print("\nStarting model training...")
	try:
		score = train_model(good_file, bad_file)
		print(f"\n{'=' * 50}")
		print(f"Training completed successfully!")
		print(f"Model accuracy: {score:.4f} ({score*100:.2f}%)")
		print(f"Model saved to: model.joblib")
		print(f"{'=' * 50}")
	except Exception as e:
		print(f"\nError during training: {e}")
		sys.exit(1)