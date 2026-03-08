from src.recommendation_engine import recommend_scholarships

gender = "female"
keyword = "minority"

results = recommend_scholarships(gender, keyword)

print(results[["scholarship_name", "provider", "amount"]])