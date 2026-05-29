# Tech Stack Recommender

DecodeLabs Artificial Intelligence Project 3

## Short Description

Tech Stack Recommender is a beginner-friendly Python project that recommends suitable tech career paths or job roles based on a user’s skills and interests. It uses content-based filtering with TF-IDF and cosine similarity to compare a user profile with a small job-role dataset.

## Project Goal

The goal of this project is to suggest the Top 3 career paths that best match the user’s input and save those recommendations in a CSV file for easy review and submission.

## Assignment Requirements

- Accept at least 3 user inputs
- Use content-based filtering
- Use TF-IDF vectorization
- Use cosine similarity
- Rank results by similarity score
- Display the Top 3 recommendations
- Save recommendations to `outputs/recommendations.csv`

## How the Project Works

Input → Process → Output

- Input: The user enters at least 3 skills or interests.
- Process: The program cleans the input, converts text into TF-IDF vectors, and compares the user profile with each job role using cosine similarity.
- Output: The Top 3 matching job roles are displayed in the terminal and saved to a CSV file.

## Content-Based Filtering

Content-based filtering recommends items by comparing the features of one item with the features of another. In this project, the user profile is compared with job-role skill descriptions. Roles with more similar skill text receive higher recommendation scores.

## TF-IDF

TF-IDF stands for Term Frequency-Inverse Document Frequency. It turns text into numerical vectors by giving higher weight to words that are important in one role description and less weight to words that appear everywhere. This helps the recommender focus on meaningful skills.

## Cosine Similarity

Cosine similarity measures how close two vectors are. A higher cosine similarity means the user profile and a job role share more relevant skill terms. The program uses this score to rank the roles from best match to weakest match.

## Dataset Description

The dataset is stored in `raw_skills.csv`. It contains 12 tech roles with three columns:

- Role title
- Required skills
- Short description

The roles included are:

- Data Scientist
- AI Engineer
- Machine Learning Engineer
- Backend Developer
- Frontend Developer
- Full Stack Developer
- DevOps Engineer
- Cloud Engineer
- Cybersecurity Analyst
- Database Administrator
- Mobile App Developer
- UI/UX Designer

## Project Structure

- `main.py` - main recommendation program
- `raw_skills.csv` - role dataset
- `requirements.txt` - required Python libraries
- `README.md` - project documentation
- `outputs/recommendations.csv` - generated recommendation file

## Technologies Used

- Python
- pandas
- scikit-learn
- numpy

## How to Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

```bash
python main.py
```

Enter your skills or interests as a comma-separated list, for example:

```text
python, machine learning, cloud
```

## Example Input

```text
python, machine learning, cloud
```

## Example Output

```text
1. AI Engineer
	Similarity Score: 57.32%

2. Data Scientist
	Similarity Score: 43.36%

3. Cloud Engineer
	Similarity Score: 15.55%
```

## Output File Generated

The final recommendation file is saved at:

`outputs/recommendations.csv`

## What I Learned

- How to build a simple recommendation system
- How content-based filtering works
- How TF-IDF transforms text into vectors
- How cosine similarity measures relevance
- How to clean user input and present results clearly
- How to save structured output to CSV

## Conclusion

This project shows how text-based recommendation logic can be used to match user skills with suitable tech career paths. It is simple, practical, and easy to explain in an internship demo.
