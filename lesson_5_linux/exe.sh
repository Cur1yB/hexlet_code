


for file in *; do  
    if [ -f "$file" ] && [ $(stat -c%s "$file") -gt 10 ]; then 
        echo "$file more than 10 bytes"
    fi 
done;
grades=(5 4 3 2)
for student in Vasya Petya Vova Grisha; do
    grade=${grades[$RANDOM % ${#grades[@]}]}
    echo "$student -- $grade"
done;