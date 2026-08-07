info = {
    "name": "Kashif",
    "cgpa": 8.9,
    "subjects": ["math", "science"],
    "class": "MCA"
}
# .keys()
# dict_keys = info.keys()
# print(dict_keys)

# .values()
# print(list(info.values()))      # Also convert into list

# print(info.get("cgpa2"))      # wrong key
# print("End of code")

# .update()
info.update({
    "city": "Delhi"
})
print(info)