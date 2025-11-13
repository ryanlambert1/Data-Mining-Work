//Question 1a Ryan Lambert (c3397980)
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;

 public class ElectionPairs {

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

        int numRows = dataset.length;


        //I decided to ouptut to file instead of screen since the ouptut
        //would only fit on a fullscreen notepad, making it easiest to read
        try 
        {
          //Hamming used integers instead of doubles so I added R (rows) and C to avoid misinterpretation
          writeMatrixToFile("Hamming-Elections-Matrix.txt", "R", "C", dataset, numRows, true, true);
          writeMatrixToFile("Jaccard-Elections-Matrix.txt", "", "", dataset, numRows, false, false);
        }
          catch (IOException e) 
          {
            e.printStackTrace();
          }
    }


    //Calculates the ouptut for both using the appropriate formulas
    private static int calculateHammingDistance(int[] row1, int[] row2) 
    {
      int distance = 0;
       for (int i = 0; i < row1.length; i++) 
       {
         if (row1[i] != row2[i])
         {
           distance++;
         }
       }
      return distance;
    }

    private static double calculateJaccardMeasure(int[] row1, int[] row2)
    {
      int intersection = 0;
      int union = 0;
       for (int i = 0; i < row1.length; i++) 
       {
         if (row1[i] == 1 || row2[i] == 1)
         {
           union++;
            if (row1[i] == 1 && row2[i] == 1)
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
        int headerPadding = isInteger ? 4 : 3;

        //Writes header
        writer.write(String.format("%-" + (cellWidth + headerPadding) + "s", rowLabel));
         for (int i = 0; i < size; i++)
         {
           writer.write(String.format("%-" + (cellWidth) + "s", colLabel + i));
         }
            writer.newLine();

         //Creates a file for each matrix
         for (int i = 0; i < size; i++)
         {
           writer.write(String.format("%-" + (cellWidth) + "s", rowLabel + i));
            for (int j = 0; j < size; j++)
            {
              if (isHamming) 
              {
                int value = calculateHammingDistance(data[i], data[j]);
                writer.write(String.format("%" + cellWidth + "d", value));
              }
                else
                {
                  double value = calculateJaccardMeasure(data[i], data[j]);
                  writer.write(String.format("%" + cellWidth + ".2f", value));
                }
            }
               writer.newLine();
         }
            System.out.println(filename + " successfully created.");
        }
    }
}
