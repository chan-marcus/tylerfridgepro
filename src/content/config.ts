import { defineCollection, z } from 'astro:content';
import { CATEGORIES } from '../data/blog';

const blog = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    // Topic on the blog page (src/data/blog.ts).
    category: z.enum(CATEGORIES)
  })
});

export const collections = { blog };
