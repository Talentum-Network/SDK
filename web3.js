import { ethers } from "ethers";

let provider;

export const connectWallet = async () => {
  provider = new ethers.JsonRpcProvider("https://mainnet.infura.io/v3/YOUR_INFURA_ID");
  return provider;
};

export const getBalance = async (address) => {
  if (!provider) await connectWallet();
  const balance = await provider.getBalance(address);
  return ethers.formatEther(balance);
};
