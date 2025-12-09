""" Pyspark Hello World """
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType

def main():
    """ Main function """
    spark = SparkSession.builder \
                .appName("Hello-World") \
                .master("local[*]") \
                .getOrCreate()


    spark.sparkContext.setLogLevel("ERROR")
    # The data needs to be a list of tuples/rows to create a DataFrame.
    # Each tuple represents a row.
    data = [(1,), (2,), (3,), (4,), (5,)]

    schema = StructType([StructField("number", IntegerType(), True)])
    # The schema can be a simple string for the column name.
    df = spark.createDataFrame(data, schema)
    df.show(n=20)

    spark.stop()

    
if __name__ == "__main__":
    main()
