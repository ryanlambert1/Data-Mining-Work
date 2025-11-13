//Question 5 Ryan Lambert (c3397980)
import java.util.Arrays;

 public class KNNHamming {


    public static void main(String[] args) {
    //Data from the the Hamming elections matrix (from ElectionPairs)
        int[][] hammingMatrix = {
            {0, 5, 6, 5, 2, 5, 6, 5, 1, 5, 6, 5, 6, 5, 4, 5, 0, 2, 4, 7, 4, 5, 7, 7, 6, 6, 8},
            {5, 0, 3, 4, 7, 6, 3, 4, 6, 6, 3, 4, 3, 2, 5, 4, 5, 7, 5, 6, 5, 6, 8, 6, 3, 7, 11},
            {6, 3, 0, 5, 4, 3, 0, 5, 5, 5, 2, 3, 2, 1, 4, 1, 6, 8, 8, 3, 8, 5, 7, 5, 6, 4, 8},
            {5, 4, 5, 0, 5, 6, 5, 4, 4, 6, 3, 6, 5, 4, 5, 6, 5, 7, 5, 4, 3, 8, 4, 6, 3, 5, 7},
            {2, 7, 4, 5, 0, 3, 4, 5, 1, 5, 4, 5, 6, 5, 4, 3, 2, 4, 6, 5, 6, 5, 5, 5, 8, 4, 6},
            {5, 6, 3, 6, 3, 0, 3, 6, 4, 4, 3, 4, 5, 4, 5, 2, 5, 5, 9, 4, 9, 4, 6, 4, 7, 5, 5},
            {6, 3, 0, 5, 4, 3, 0, 5, 5, 5, 2, 3, 2, 1, 4, 1, 6, 8, 8, 3, 8, 5, 7, 5, 6, 4, 8},
            {5, 4, 5, 4, 5, 6, 5, 0, 4, 6, 3, 4, 3, 4, 3, 6, 5, 7, 5, 6, 3, 4, 6, 2, 5, 5, 9},
            {1, 6, 5, 4, 1, 4, 5, 4, 0, 4, 5, 4, 5, 4, 3, 4, 1, 3, 5, 6, 5, 6, 6, 6, 7, 5, 7},
            {5, 6, 5, 6, 5, 4, 5, 6, 4, 0, 5, 4, 5, 4, 3, 4, 5, 5, 9, 4, 9, 8, 8, 8, 5, 5, 5},
            {6, 3, 2, 3, 4, 3, 2, 3, 5, 5, 0, 5, 4, 3, 4, 3, 6, 8, 8, 3, 6, 5, 5, 3, 4, 4, 8},
            {5, 4, 3, 6, 5, 4, 3, 4, 4, 4, 5, 0, 1, 2, 5, 2, 5, 7, 5, 6, 7, 6, 10, 6, 7, 7, 7},
            {6, 3, 2, 5, 6, 5, 2, 3, 5, 5, 4, 1, 0, 1, 4, 3, 6, 8, 6, 5, 6, 5, 9, 5, 6, 6, 8},
            {5, 2, 1, 4, 5, 4, 1, 4, 4, 4, 3, 2, 1, 0, 3, 2, 5, 7, 7, 4, 7, 6, 8, 6, 5, 5, 9},
            {4, 5, 4, 5, 4, 5, 4, 3, 3, 3, 4, 5, 4, 3, 0, 5, 4, 4, 8, 3, 6, 5, 7, 5, 4, 4, 8},
            {5, 4, 1, 6, 3, 2, 1, 6, 4, 4, 3, 2, 3, 2, 5, 0, 5, 7, 7, 4, 9, 6, 8, 6, 7, 5, 7},
            {0, 5, 6, 5, 2, 5, 6, 5, 1, 5, 6, 5, 6, 5, 4, 5, 0, 2, 4, 7, 4, 5, 7, 7, 6, 6, 8},
            {2, 7, 8, 7, 4, 5, 8, 7, 3, 5, 8, 7, 8, 7, 4, 7, 2, 0, 6, 7, 6, 5, 7, 7, 6, 8, 6},
            {4, 5, 8, 5, 6, 9, 8, 5, 5, 9, 8, 5, 6, 7, 8, 7, 4, 6, 0, 9, 2, 7, 7, 7, 6, 8, 8},
            {7, 6, 3, 4, 5, 4, 3, 6, 6, 4, 3, 6, 5, 4, 3, 4, 7, 7, 9, 0, 7, 6, 6, 6, 3, 3, 5},
            {4, 5, 8, 3, 6, 9, 8, 3, 5, 9, 6, 7, 6, 7, 6, 9, 4, 6, 2, 7, 0, 5, 5, 5, 4, 6, 8},
            {5, 6, 5, 8, 5, 4, 5, 4, 6, 8, 5, 6, 5, 6, 5, 6, 5, 5, 7, 6, 5, 0, 6, 2, 7, 5, 7},
            {7, 8, 7, 4, 5, 6, 7, 6, 6, 8, 5, 10, 9, 8, 7, 8, 7, 7, 7, 6, 5, 6, 0, 4, 7, 3, 5},
            {7, 6, 5, 6, 5, 4, 5, 2, 6, 8, 3, 6, 5, 6, 5, 6, 7, 7, 7, 6, 5, 2, 4, 0, 7, 5, 7},
            {6, 3, 6, 3, 8, 7, 6, 5, 7, 5, 4, 7, 6, 5, 4, 7, 6, 6, 6, 3, 4, 7, 7, 7, 0, 6, 8},
            {6, 7, 4, 5, 4, 5, 4, 5, 5, 5, 4, 7, 6, 5, 4, 5, 6, 8, 8, 3, 6, 5, 3, 5, 6, 0, 6},
            {8, 11, 8, 7, 6, 5, 8, 9, 7, 5, 8, 7, 8, 9, 8, 7, 8, 6, 8, 5, 8, 7, 5, 7, 8, 6, 0}
        };


        int k = 2; //From assignment spec
        int n = hammingMatrix.length; 
        int[][] knnGraph = calculateKNN(hammingMatrix, k);

        printKNNGraph(knnGraph);
    }


    private static int[][] calculateKNN(int[][] hammingMatrix, int k) 
    {
      int n = hammingMatrix.length;
      int[][] knnGraph = new int[n][];

       for (int i = 0; i < n; i++)
       {
         int[] neighbours = new int[k];
         int[] distances = new int[k];
         Arrays.fill(distances, Integer.MAX_VALUE);

          //Finds the k-nearest neighbours
          for (int j = 0; j < n; j++)
          {
            if (i != j)
            {
              int distance = hammingMatrix[i][j];
               //Updates the nearest neighbours
               for (int m = 0; m < k; m++)
               {
                 if (distance < distances[m])
                 {
                    //Shifts the rest of the neighbours
                    for (int l = k - 1; l > m; l--)
                    {
                      distances[l] = distances[l - 1];
                      neighbours[l] = neighbours[l - 1];
                    }
                      //Inserts the new neighbour
                      distances[m] = distance;
                      neighbours[m] = j;
                      break;
                  }
                }
              }
            }
           knnGraph[i] = neighbours;
        }
       return knnGraph;
    }


    private static void printKNNGraph(int[][] knnGraph)
    {
      for (int i = 0; i < knnGraph.length; i++)
      {
        System.out.print("Node " + i + " has nearest neighbours: ");
         for (int j : knnGraph[i])
         {
           System.out.print(j + " ");
         }
         System.out.println();
      }
   }
}
