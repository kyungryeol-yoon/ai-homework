import time, random
from functools import wraps
from typing import get_type_hints
import inspect

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)       # 원래 함수 실행
        elapsed = time.time() - start
        print(f"{func.__name__} 실행 시간: {elapsed:.2f}초")  # 시간 출력
        return result                         # 원래 결과 반환
    return wrapper                            # 실행하지 않고 반환만!

@timer
def slow_function():
    """느린 함수입니다"""
    time.sleep(1.5)
    return "done"


def retry(max_attempts: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for i in range(max_attempts):
                try:
                    result = func(*args, **kwargs)
                    print(f"{func.__name__} 시도 {i+1}/{max_attempts} 성공")
                    return result
                except Exception as e:
                    last_exception = e
                    print(f"{func.__name__} 시도 {i+1}/{max_attempts} 실패: {e}")
            raise last_exception
        return wrapper
    return decorator

@retry(max_attempts=3)
def unstable_api_call():
    if random.random() < 0.5:
        raise ConnectionError("서버 응답 없음")
    return {"status": "ok"}

def validate_types(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        hints = get_type_hints(func)           # → {'a': int, 'b': int, 'return': int}
        sig = inspect.signature(func)
        params = list(sig.parameters.keys())   # → ['a', 'b']
        
        for param_name, value in zip(params, args):
            # print(param_name, value)
            if not isinstance(value, hints[param_name]):
                # raise TypeError(f"인자는 정수(int)여야 합니다. 받은 타입: {type(param_name)}")
                raise TypeError(f"'{param_name}'의 타입이 {hints[param_name].__name__}여야 하지만 {type(value).__name__}이 전달됨")
        return func(*args, **kwargs)
    return wrapper

@validate_types
def add(a: int, b: int) -> int:    # ← 타입 힌트가 있어야 함
    return a + b

@validate_types
def greet(name: str, count: int) -> str:  # ← 이것도 검증 가능해야
    return name * count

if __name__ == "__main__":
    slow_function()
    print(slow_function.__name__)
    print(slow_function.__doc__)

    result = unstable_api_call()
    print(unstable_api_call.__name__)
    
    add_text = inspect.signature(add)
    print(add_text)
    print(add(1, 2))       # → 3 (정상)
    print(add("1", "2"))     # → TypeError: 'a'의 타입이 int여야 하지만 str이 전달됨
    print(greet(123, 3))