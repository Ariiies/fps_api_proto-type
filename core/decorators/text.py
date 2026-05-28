import functools, inspect
from utils import clean_text


# decorator function to ensure text is cleaned before extraction
def ensure_clean_text(func):
    '''
    Decorator to ensure the full_text argument is cleaned before extraction, uses inspect to access the parameter by name, not position.
    Signature is cached at decoration time for performance.
    '''
    sig = inspect.signature(func)  # cached once at decoration time
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        # bind arguments to function parameters by name
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()

        # access full_text by name, not position (refactor-safe)
        full_text = bound.arguments.get('full_text')
        
        # early return if no text to clean
        if not full_text or not isinstance(full_text, str): return {}
        
        # clean and update the argument
        bound.arguments['full_text'] = clean_text(full_text)

        # call the original function with cleaned text
        return func(*bound.args, **bound.kwargs)
    
    return wrapper