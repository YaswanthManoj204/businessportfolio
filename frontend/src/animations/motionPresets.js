export const EASE_EDITORIAL = [0.22, 1, 0.36, 1]

export const fadeUpVariant = {
  hidden: { opacity: 0, y: 18 },
  visible: (delay = 0) => ({
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.7,
      delay,
      ease: EASE_EDITORIAL,
    },
  }),
}

export const imageRevealVariant = {
  hidden: { opacity: 0, scale: 1.03 },
  visible: {
    opacity: 1,
    scale: 1,
    transition: {
      duration: 0.9,
      ease: EASE_EDITORIAL,
    },
  },
}

export const viewportConfig = {
  once: true,
  amount: 0.15,
}
