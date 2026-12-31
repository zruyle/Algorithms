# Lines 2-6 create a runtime context of Apache Spark
import findspark
findspark.init()
from pyspark.sql import SparkSession
spark = SparkSession.builder.master("local[*]").getOrCreate()
sc = spark.sparkContext

wordslist = ['python', 'java', 'ottawa', 'ottawa', 'java', 'news']
wordsRDD = sc.parallelize(wordslist, 4)
# Print out the type of wordsRDD
print(wordsRDD.collect())
# The following uses a map function to convert the words into a key-value pair
wordPairs = wordsRDD.map(lambda w: (w, 1))
print(wordPairs.collect())
# The following uses the reduce function to aggregate the words
wordCountsCollected = wordPairs.reduceByKey(lambda x,y: x+y)
print(wordCountsCollected.collect())

# The above counts the words collected and tells how many are in the list