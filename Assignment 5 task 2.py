original_list = list(range(1, 11))
print(f"Original list: {original_list}")

extracted_list = original_list[:5]
print(f"Extracted first five elements: {extracted_list}")

extracted_list.reverse()
reversed_list = extracted_list

print(f"Reversed extracted elements: {reversed_list}")