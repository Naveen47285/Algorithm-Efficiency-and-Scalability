from hash_table import ChainedHashMap

ht = ChainedHashMap()

ht.insert("apple", 10)
ht.insert("banana", 20)
ht.insert("grape", 30)

print("Search apple:", ht.search("apple"))

ht.delete("banana")
print("After delete banana:", ht.search("banana"))