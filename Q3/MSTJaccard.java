//Question 3 Ryan Lambert (c3397980)
import java.util.*;

 public class MSTJaccard {


    public static void main(String[] args)
    {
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

        double[][] distanceMatrix = convertJaccardToDistanceMatrix(jaccardMatrix);
        List<Edge> edges = matrixToEdgeList(distanceMatrix);
        List<Edge> mst = kruskal(distanceMatrix.length, edges);

        //I added the entire graph as a way to validate the MST
        printEdges(edges, "All Graph Edges with Weights:");
        printEdges(mst, "\nMinimum Spanning Tree (MST) edges with weights:");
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


    //Convert Jaccard matrix to a distance matrix
    public static double[][] convertJaccardToDistanceMatrix(double[][] jaccardMatrix)  
    {
      int numVertices = jaccardMatrix.length;
      double[][] distanceMatrix = new double[numVertices][numVertices];

       for (int i = 0; i < numVertices; i++) 
       {
         for (int j = i + 1; j < numVertices; j++) 
         {
           double distance = 1 - jaccardMatrix[i][j];
           distanceMatrix[i][j] = distance;
           distanceMatrix[j][i] = distance;
         }
       }
      return distanceMatrix;
    }

    //Converts distance matrix to edge list
    public static List<Edge> matrixToEdgeList(double[][] distanceMatrix) 
    {
      List<Edge> edges = new ArrayList<>();
      int numVertices = distanceMatrix.length;

       for (int i = 0; i < numVertices; i++)
       {
         for (int j = i + 1; j < numVertices; j++) 
         {
           double weight = distanceMatrix[i][j];
            if (weight > 0) 
            { 
              edges.add(new Edge(i, j, weight));
            }
         }
       }
       return edges;
    }


    //Data structure for Kruskal's algorithm
    static class UnionFind {

      private final int[] parent, rank;

      public UnionFind(int size) 
      {
        parent = new int[size];
        rank = new int[size];
        Arrays.setAll(parent, i -> i);
      }

        public int find(int u) 
        {
          if (parent[u] != u) 
          {
            parent[u] = find(parent[u]);
          }
            return parent[u];
        }

        public void union(int u, int v) 
        {
          int rootU = find(u);
          int rootV = find(v);

           if (rootU != rootV) 
           {
             if (rank[rootU] > rank[rootV])
             {
               parent[rootV] = rootU;
             }
               else if (rank[rootU] < rank[rootV])
               {
                 parent[rootU] = rootV;
               } 
                 else 
                 {
                   parent[rootV] = rootU;
                   rank[rootU]++;
                 }
            }
        }
  }


    //Kruskal's algorithm for MST
    public static List<Edge> kruskal(int numVertices, List<Edge> edges) 
    {
      Collections.sort(edges, Comparator.comparingDouble(e -> e.weight));
      UnionFind uf = new UnionFind(numVertices);
      List<Edge> mst = new ArrayList<>();

       for (Edge edge : edges)
       {
         int rootU = uf.find(edge.src);
         int rootV = uf.find(edge.dest);

          if (rootU != rootV) 
          {
            mst.add(edge);
            uf.union(rootU, rootV);
          }
       }
       return mst;
    }

    

    //Prints weighted edges to screen
     public static void printEdges(List<Edge> edges, String title) 
     {
       System.out.println(title);
        for (Edge edge : edges) 
        {
          System.out.printf("Edge %d connects to %d, with Weight %.2f%n", edge.src, edge.dest, edge.weight);
        }
    }
}
