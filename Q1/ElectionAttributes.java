//Question 1b Ryan Lambert (c3397980), this file is mostly the same as 1a but with columns instead of rows
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;

 public class ElectionAttributes {

    public static void main(String[] args) {

        //Data from the elections file provided under canvas datasets
        int[][] dataset = {
            {0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0},
            {1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0},
            {1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0},
            {1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0},
            {0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0},
            {0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1},
            {1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0},
            {1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0},
            {0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0},
            {0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0},
            {1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0},
            {0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0},
            {1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0},
            {1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0},
            {1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0},
            {0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0},
            {0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0},
            {0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1},
            {0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0},
            {1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0},
            {1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0},
            {1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1},
            {1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1},
            {1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1},
            {1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0},
            {1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0},
            {0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1}
        };

        int numCols = dataset[0].length;


        //I decided to ouptut to file instead of screen since the ouptut
        //would only fit on a fullscreen notepad, making it easiest to read
        try 
        {
          writeMatrixToFile("Hamming-Attributes-Matrix.txt", "R", "C", dataset, numCols, true, true);
            writeMatrixToFile("Jaccard-Attributes-Matrix.txt", "", "", dataset, numCols, false, false);
        } 
          catch (IOException e)
          {
            e.printStackTrace();
          }
     }

  
    private static int[] getColumn(int[][] data, int colIndex) 
    {
      int numRows = data.length;
      int[] column = new int[numRows];
       for (int i = 0; i < numRows; i++) 
       {
         column[i] = data[i][colIndex];
       }
      return column;
    }


    //Calculates the ouptut for both using the appropriate formulas
    private static int calculateHammingDistance(int[] col1, int[] col2)
    {
      int distance = 0;
       for (int i = 0; i < col1.length; i++) 
       {
         if (col1[i] != col2[i])
         {
           distance++;
         }
       }
      return distance;
    }

    private static double calculateJaccardMeasure(int[] col1, int[] col2) 
    {
      int intersection = 0;
      int union = 0;
       for (int i = 0; i < col1.length; i++)
       {
         if (col1[i] == 1 || col2[i] == 1) 
         {
           union++;
            if (col1[i] == 1 && col2[i] == 1) 
            {
              intersection++;
            }
         }
       }
      return union == 0 ? 0 : (double) intersection / union;
    }


    private static void writeMatrixToFile(String filename, String rowLabel, String colLabel, int[][] data, int size, boolean isInteger, boolean isHamming) throws IOException 
    {
      try (BufferedWriter writer = new BufferedWriter(new FileWriter(filename)))
      {
        //Sets spacing for each file to make them easier to read
        int cellWidth = isInteger ? 5 : 7;  
        int headerPadding = isInteger ? 2 : 1;
        int headerOffset = 3;

        //Writes header
        writer.write(String.format("%-" + (cellWidth + headerPadding + headerOffset) + "s", rowLabel));
         for (int i = 0; i < size; i++)
         {
           writer.write(String.format("%-" + (cellWidth) + "s", colLabel + i));
         }
            writer.newLine();

         //Creates a file for each matrix
         for (int i = 0; i < size; i++)
         {
          writer.write(String.format("%-" + (cellWidth + headerPadding) + "s", rowLabel + i));
            for (int j = 0; j < size; j++)
            {
              int[] colI = getColumn(data, i);
              int[] colJ = getColumn(data, j);
               if (isHamming) 
               {
                 int value = calculateHammingDistance(colI, colJ);
                 writer.write(String.format("%" + cellWidth + "d", value));
               }
                else
                {
                  double value = calculateJaccardMeasure(colI, colJ);
                  writer.write(String.format("%" + cellWidth + ".2f", value));
                }
            }
               writer.newLine();
         }
            System.out.println(filename + " successfully created.");
        }
    }
}

