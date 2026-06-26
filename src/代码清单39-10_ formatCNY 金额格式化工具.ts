export function formatCNY(value: string | number | null | undefined): string {
  if (value === null || value === undefined) return '¥0.00';
  const str = typeof value === 'number' ? value.toFixed(2) : value;
  const [intPart, decPart = '00'] = str.split('.');
  const padded = intPart.padStart(1, '0');
  const withComma = padded.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  return `¥${withComma}.${decPart.padEnd(2, '0').slice(0, 2)}`;
}