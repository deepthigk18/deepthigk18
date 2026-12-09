#include<stdio.h>
#include<stdlib.h>
struct node {
    int data;
    struct node *left,*right;
};
struct node * createnode();
void preorder(struct node *);
void postorder(struct node *);
void inorder(struct node *);

void main()
{
    struct node *root=NULL;
    root=createnode();
    printf("preorder binary tree:");
    preorder(root);
    printf("postorder binary tree:");
    postorder(root);
    printf("inorder binary tree:");
    inorder(root);
}
struct node *createnode(){
    int x;
    struct node *newnode;
    newnode=(struct node *)malloc(sizeof(struct node));
    printf("enter the data:");
    scanf("%d",&x);
    if(x==-1){
        return NULL;
    }
    newnode->data=x;
    printf("enter the left data %d\n",&x);
    newnode->left=createnode();
    printf("enter the right data %d\n",&x);
    newnode->right=createnode();
    return newnode;

}
 void preorder(struct node * root)
{
    if(root==NULL)
    {
        return;
    }
    printf("%d",root->data);
    preorder(root->left);
    preorder(root->right);
}

void postorder(struct node * root)
{
    if(root==NULL)
    {
        return;
    }
    postorder(root->left);
    postorder(root->right);
    printf("%d",root->data);
}
void inorder(struct node * root)
{
    if(root==NULL)
    {
        return;
    }
    inorder(root->left);
    printf("%d",root->data);
    inorder(root->right); 
}