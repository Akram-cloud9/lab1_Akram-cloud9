#!/bin/bash

mkdir -p archive

timestamp=$(date +"%Y%m%d-%H%M%S")

new_name="grades_$timestamp.csv"

mv grades.csv archive/$new_name

touch grades.csv

echo "$timestamp - grades.csv archived as $new_name" >> organizer.log

echo "Done archiving."
