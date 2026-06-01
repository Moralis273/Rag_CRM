from app.query.transformer import QueryTransformer

transformer = QueryTransformer()

query = "как работают сущности?"

result = transformer.transform(query)

print(result)