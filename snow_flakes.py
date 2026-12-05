def snowflake_generator(multiline_string):
    # Divide a string em linhas
    lines = multiline_string.split('\n')
    
    # Processa cada linha: original + invertida
    processed_lines = [line + line[::-1] for line in lines]
    
    # Une as linhas novamente com \n
    return '\n'.join(processed_lines)

# Exemplo de uso:
input_str = "* \n *\n* "
result = snowflake_generator(input_str)
print(result)
