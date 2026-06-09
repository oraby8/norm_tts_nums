from pynumber_ar.normalizer import ArabicNormalizer
tn = ArabicNormalizer(dialect="uae", preset="financial")
from time import time
if __name__ == "__main__":
    text = "شكرًا! رقم هاتفك المحمول 31232156 سأحفظه الآن."
    start_time = time()
    print(tn.normalize(text))
    end_time = time()
    print(f"Time taken: {end_time - start_time} seconds")
