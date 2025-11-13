//Question 2 Ryan Lambert (c3397980)
import java.util.*;

 public class RNGHamming {
    

    public static void main(String[] args) {
      //Data from the the Jaccard attributes matrix (from ElectionAttributes)
      int[][] hammingMatrix = {
            {0, 7, 16, 12, 18, 14, 12, 15, 16, 16, 14, 16},
            {7, 0, 15, 19, 11, 15, 7, 16, 19, 17, 11, 17},
            {16, 15, 0, 8, 14, 12, 12, 13, 10, 6, 14, 8},
            {12, 19, 8, 0, 20, 10, 14, 15, 10, 6, 14, 10},
            {18, 11, 14, 20, 0, 18, 12, 15, 18, 16, 14, 16},
            {14, 15, 12, 10, 18, 0, 16, 13, 10, 10, 10, 8},
            {12, 7, 12, 14, 12, 16, 0, 15, 18, 14, 8, 16},
            {15, 16, 13, 15, 15, 13, 15, 0, 9, 17, 13, 19},
            {16, 19, 10, 10, 18, 10, 18, 9, 0, 12, 12, 10},
            {16, 17, 6, 6, 16, 10, 14, 17, 12, 0, 12, 6},
            {14, 11, 14, 14, 14, 10, 8, 13, 12, 12, 0, 14},
            {16, 17, 8, 10, 16, 8, 16, 19, 10, 6, 14, 0}
        };


        List<Edge> rngEdges = calculateRNG(hammingMatrix);
        printRNG(rngEdges);
    }


    //Represents edges of the graph
    static class Edge
    {
      int src, dest, weight;

      public Edge(int src, int dest, int weight) 
      {
        this.src = src;
        this.dest = dest;
        this.weight = weight;
      }
    }


    public static List<Edge> calculateRNG(int[][] hammingMatrix) 
    {
      int numVertices = hammingMatrix.length;
      List<Edge> edges = new ArrayList<>();

      //Converts matrix to edge list and calculates RNG
       for (int i = 0; i < numVertices; i++) 
       {
         for (int j = i + 1; j < numVertices; j++)
         {
           if (hammingMatrix[i][j] > 0)
           {
             Edge edge = new Edge(i, j, hammingMatrix[i][j]);
             boolean isRNGEdge = true;

              for (int k = 0; k < numVertices; k++) 
              {
                if (k != i && k != j) 
                {
                  double distUToW = hammingMatrix[i][k];
                  double distVToW = hammingMatrix[j][k];
                  double distUToV = edge.weight;

                  if (distUToW < distUToV && distVToW < distUToV) 
                  {
                    isRNGEdge = false;
                    break;
                  }
                }
              }

               if (isRNGEdge)
               {
                 edges.add(edge);
               }
             }
           }
        }
      return edges;
    }


    //Print RNG weighted edges to screen
    public static void printRNG(List<Edge> rngEdges) 
    {
      System.out.println("Relative Neighborhood Graph (RNG) edges with weights:");
       for (Edge edge : rngEdges) 
       {
         System.out.println("Edge " + edge.src + " connects to " + edge.dest + ", with Weight " + edge.weight);
       }
    }

  
}
