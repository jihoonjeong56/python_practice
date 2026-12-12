import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

for text in ["Hello world", "안녕하세요"]:
    tokens = enc.encode(text)
    print(text, "->", len(tokens), "토큰", tokens)


pairs = [
    ("Hello, how can I help you?", "안녕하셍, 무엇을 도와드릴까요?"),
    ("Summarize the attached report.", "첨부된 보고서를 요약해 주세요."),
]

for en, ko in pairs:
    en_tokens = enc.encode(en)
    ko_tokens = enc.encode(ko)
    print(f"영어({len(en_tokens)}토큰) vs 한국어({len(ko_tokens)}토큰)")


# 결과를 보면 한국어가 영어보다 더 많은 토큰을 소모함을 알 수 있음


# 긴글 비교
def estimate_cost(text, price_per_million_tokens):
    tokens = len(enc.encode(text))
    return tokens / 1_000_000 * price_per_million_tokens


long_text = "안녕하세요. " * 1000
print(estimate_cost(long_text, 3.0))
