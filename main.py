from hashTable import HashTable

size = int(input("Define the hash table size: "));
hash_table = HashTable(size);

print("Insert int values (digit -1 to finish): ");
while True:
    value = int(input("> "));
    if value == -1:
        break
    hash_table.insert(value);

hash_table.display();