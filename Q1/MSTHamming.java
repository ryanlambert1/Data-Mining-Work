//Question 1c Ryan Lambert (c3397980)
import java.util.*;

 public class MSTHamming {


    public static void main(String[] args) 
    {
      //Data from the the Hamming attributes matrix (from ElectionAttributes)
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

        List<Edge> edges = matrixToEdgeList(hammingMatrix);
        List<Edge> mst = kruskal(hammingMatrix.length, edges);

        //I added the entire graph as a way to validate the MST
        printEdges("Entire graph with weighted edges:", edges);
        printEdges("\nMinimum Spanning Tree (MST) with weighted edges:", mst);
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


    //Converts Hamming matrix to edge list
    public static List<Edge> matrixToEdgeList(int[][] hammingMatrix) 
    {
      List<Edge> edges = new ArrayList<>();
      int numVertices = hammingMatrix.length;

       for (int i = 0; i < numVertices; i++) 
       {
         for (int j = i + 1; j < numVertices; j++)
         {
           if (hammingMatrix[i][j] > 0) { //Ensures negatives are ignored
            edges.add(new Edge(i, j, hammingMatrix[i][j]));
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

    //Kruskal's algorithm for MST, I tried Prim's first but it wouldn't work
    public static List<Edge> kruskal(int numVertices, List<Edge> edges)
    {
      edges.sort(Comparator.comparingInt(e -> e.weight));
      UnionFind uf = new UnionFind(numVertices);
      List<Edge> mst = new ArrayList<>();

       for (Edge edge : edges) 
       {
         if (uf.find(edge.src) != uf.find(edge.dest))
         {
           mst.add(edge);
           uf.union(edge.src, edge.dest);
         }
       }
        return mst;
    }

    //Prints weighted edges to screen
    public static void printEdges(String title, List<Edge> edges)
    {
      System.out.println(title);
       for (Edge edge : edges)
       {
         System.out.println("Edge " + edge.src + " connects to " + edge.dest + ", with Weight " + edge.weight);
       }
    }

   }
