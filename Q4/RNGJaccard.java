//Question 4 Ryan Lambert (c3397980)
import java.util.*;

 public class RNGJaccard {


     public static void main(String[] args) {
       //Data from the the Jaccard attributes matrix (from ElectionAttributes)
       double[][] jaccardMatrix = {
            {1.00, 0.65, 0.16, 0.33, 0.31, 0.26, 0.43, 0.35, 0.20, 0.11, 0.26, 0.16},
            {0.65, 1.00, 0.21, 0.14, 0.52, 0.25, 0.63, 0.33, 0.14, 0.11, 0.39, 0.15},
            {0.16, 0.21, 1.00, 0.27, 0.26, 0.08, 0.25, 0.24, 0.17, 0.25, 0.00, 0.20},
            {0.33, 0.14, 0.27, 1.00, 0.13, 0.23, 0.22, 0.21, 0.23, 0.33, 0.07, 0.17},
            {0.31, 0.52, 0.26, 0.13, 1.00, 0.18, 0.45, 0.38, 0.18, 0.16, 0.30, 0.20},
            {0.26, 0.25, 0.08, 0.23, 0.18, 1.00, 0.16, 0.28, 0.23, 0.09, 0.23, 0.27},
            {0.43, 0.63, 0.25, 0.22, 0.45, 0.16, 1.00, 0.32, 0.10, 0.13, 0.47, 0.11},
            {0.35, 0.33, 0.24, 0.21, 0.38, 0.28, 0.32, 1.00, 0.44, 0.06, 0.28, 0.05},
            {0.20, 0.14, 0.17, 0.23, 0.18, 0.23, 0.10, 0.44, 1.00, 0.00, 0.14, 0.17},
            {0.11, 0.11, 0.25, 0.33, 0.16, 0.09, 0.13, 0.06, 0.00, 1.00, 0.00, 0.25},
            {0.26, 0.39, 0.00, 0.07, 0.30, 0.23, 0.47, 0.28, 0.14, 0.00, 1.00, 0.00},
            {0.16, 0.15, 0.20, 0.17, 0.20, 0.27, 0.11, 0.05, 0.17, 0.25, 0.00, 1.00}
        };


       List<Edge> rngEdges = calculateRNG(jaccardMatrix);
       printRNG(rngEdges);
    }


    //Represents edges of the graph
    static class Edge 
    {
      int src, dest;
      double weight;

      public Edge(int src, int dest, double weight) 
      {
        this.src = src;
        this.dest = dest;
        this.weight = weight;
      }
    }


    public static List<Edge> calculateRNG(double[][] jaccardMatrix) 
    {
      int numVertices = jaccardMatrix.length;
      double[][] distanceMatrix = new double[numVertices][numVertices];

      //Converts Jaccard matrix to distance matrix
       for (int i = 0; i < numVertices; i++)
       {
         for (int j = i + 1; j < numVertices; j++)
         {
           double distance = 1 - jaccardMatrix[i][j];
           distanceMatrix[i][j] = distance;
           distanceMatrix[j][i] = distance;
         }
       }

        //Calculates RNG edges
        List<Edge> rngEdges = new ArrayList<>();
         for (int i = 0; i < numVertices; i++)
         {
           for (int j = i + 1; j < numVertices; j++)
           {
             double weight = distanceMatrix[i][j];
              if (weight > 0)
              { 
                boolean isRNGEdge = true;
                 for (int k = 0; k < numVertices; k++)
                 {
                   if (k != i && k != j)
                   {
                     double distUToW = distanceMatrix[i][k];
                     double distVToW = distanceMatrix[j][k];
                      if (distUToW < weight && distVToW < weight)
                      {
                        isRNGEdge = false;
                        break;
                      }
                    }
                  }
                    if (isRNGEdge)
                    {
                      rngEdges.add(new Edge(i, j, weight));
                    }
                }
            }
        }
       return rngEdges;
    }


    //Print RNG weighted edges to screen
    public static void printRNG(List<Edge> rngEdges) 
    {
      System.out.println("Relative Neighborhood Graph (RNG) edges with weights:");
       for (Edge edge : rngEdges)
       {
         System.out.printf("Edge %d connects to %d, with Weight %.2f%n", edge.src, edge.dest, edge.weight);
       }
    }

  
}
