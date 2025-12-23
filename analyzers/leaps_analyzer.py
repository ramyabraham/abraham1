"""Analyze stocks for LEAPS (Long-term Equity Anticipation Securities) suitability."""
import pandas as pd
import numpy as np
from typing import Dict, Any, List, Tuple
from datetime import datetime


class LEAPSAnalyzer:
    """Analyzes stocks for LEAPS options trading suitability."""

    def __init__(self):
        """Initialize the analyzer."""
        self.scoring_weights = {
            'financial_strength': 0.30,
            'growth_potential': 0.25,
            'valuation': 0.20,
            'profitability': 0.15,
            'momentum': 0.10
        }

    def analyze(self, metrics: Dict[str, Any], historical_data: pd.DataFrame = None) -> Dict[str, Any]:
        """
        Perform comprehensive LEAPS analysis.

        Args:
            metrics: Key financial metrics
            historical_data: Historical price data

        Returns:
            Analysis results with scores and recommendation
        """
        results = {
            'ticker': metrics.get('company_name', 'Unknown'),
            'analysis_date': datetime.now().strftime('%Y-%m-%d'),
            'scores': {},
            'criteria_analysis': {},
            'overall_score': 0,
            'recommendation': '',
            'strengths': [],
            'concerns': [],
            'summary': ''
        }

        # Analyze different aspects
        results['scores']['financial_strength'] = self._analyze_financial_strength(metrics)
        results['scores']['growth_potential'] = self._analyze_growth_potential(metrics)
        results['scores']['valuation'] = self._analyze_valuation(metrics)
        results['scores']['profitability'] = self._analyze_profitability(metrics)

        if historical_data is not None:
            results['scores']['momentum'] = self._analyze_momentum(historical_data, metrics)
        else:
            results['scores']['momentum'] = 50  # Neutral if no data

        # Calculate overall score
        results['overall_score'] = self._calculate_overall_score(results['scores'])

        # Generate recommendation
        results['recommendation'] = self._generate_recommendation(results['overall_score'])

        # Identify strengths and concerns
        results['strengths'], results['concerns'] = self._identify_key_points(metrics, results['scores'])

        # Generate summary
        results['summary'] = self._generate_summary(metrics, results)

        # Add detailed criteria analysis
        results['criteria_analysis'] = self._detailed_criteria_analysis(metrics)

        return results

    def _analyze_financial_strength(self, metrics: Dict[str, Any]) -> float:
        """Analyze financial strength (0-100 score)."""
        score = 50  # Start neutral

        # Debt-to-Equity (lower is better)
        debt_to_equity = metrics.get('debt_to_equity', 100)
        if debt_to_equity < 30:
            score += 15
        elif debt_to_equity < 50:
            score += 10
        elif debt_to_equity < 100:
            score += 5
        elif debt_to_equity > 200:
            score -= 15

        # Current Ratio (higher is better, but not too high)
        current_ratio = metrics.get('current_ratio', 0)
        if 1.5 <= current_ratio <= 3.0:
            score += 15
        elif 1.0 <= current_ratio < 1.5:
            score += 10
        elif current_ratio < 1.0:
            score -= 10

        # Market Cap (larger is generally safer for LEAPS)
        market_cap = metrics.get('market_cap', 0)
        if market_cap > 10_000_000_000:  # > $10B
            score += 10
        elif market_cap > 2_000_000_000:  # > $2B
            score += 5
        elif market_cap < 500_000_000:  # < $500M
            score -= 10

        # ROE (higher is better)
        roe = metrics.get('roe', 0)
        if roe > 0.20:
            score += 10
        elif roe > 0.15:
            score += 5
        elif roe < 0.05:
            score -= 10

        return max(0, min(100, score))

    def _analyze_growth_potential(self, metrics: Dict[str, Any]) -> float:
        """Analyze growth potential (0-100 score)."""
        score = 50

        # Revenue Growth
        revenue_growth = metrics.get('revenue_growth', 0)
        if revenue_growth > 0.20:
            score += 20
        elif revenue_growth > 0.10:
            score += 15
        elif revenue_growth > 0.05:
            score += 10
        elif revenue_growth < 0:
            score -= 15

        # Earnings Growth
        earnings_growth = metrics.get('earnings_growth', 0)
        if earnings_growth > 0.25:
            score += 20
        elif earnings_growth > 0.15:
            score += 15
        elif earnings_growth > 0.05:
            score += 10
        elif earnings_growth < 0:
            score -= 15

        # PEG Ratio (lower is better for growth)
        peg_ratio = metrics.get('peg_ratio', 2.0)
        if 0 < peg_ratio < 1.0:
            score += 10
        elif 1.0 <= peg_ratio < 1.5:
            score += 5
        elif peg_ratio > 2.0:
            score -= 5

        return max(0, min(100, score))

    def _analyze_valuation(self, metrics: Dict[str, Any]) -> float:
        """Analyze valuation metrics (0-100 score)."""
        score = 50

        # P/E Ratio (reasonable range)
        pe_ratio = metrics.get('pe_ratio', 0)
        if 10 < pe_ratio < 25:
            score += 15
        elif 25 <= pe_ratio < 35:
            score += 10
        elif pe_ratio > 50:
            score -= 15
        elif pe_ratio <= 0:
            score -= 20

        # Forward P/E
        forward_pe = metrics.get('forward_pe', 0)
        if forward_pe > 0 and forward_pe < pe_ratio:
            score += 10  # Expecting earnings growth

        # Price-to-Book
        pb_ratio = metrics.get('price_to_book', 0)
        if 1.0 < pb_ratio < 3.0:
            score += 10
        elif pb_ratio < 1.0:
            score += 15  # Potentially undervalued
        elif pb_ratio > 5.0:
            score -= 10

        # Target Price vs Current Price
        current_price = metrics.get('current_price', 0)
        target_price = metrics.get('target_price', 0)
        if target_price > 0 and current_price > 0:
            upside = (target_price - current_price) / current_price
            if upside > 0.20:
                score += 15
            elif upside > 0.10:
                score += 10
            elif upside < -0.10:
                score -= 10

        return max(0, min(100, score))

    def _analyze_profitability(self, metrics: Dict[str, Any]) -> float:
        """Analyze profitability metrics (0-100 score)."""
        score = 50

        # Profit Margin
        profit_margin = metrics.get('profit_margin', 0)
        if profit_margin > 0.20:
            score += 20
        elif profit_margin > 0.15:
            score += 15
        elif profit_margin > 0.10:
            score += 10
        elif profit_margin < 0.05:
            score -= 10
        elif profit_margin < 0:
            score -= 20

        # Operating Margin
        operating_margin = metrics.get('operating_margin', 0)
        if operating_margin > 0.20:
            score += 15
        elif operating_margin > 0.15:
            score += 10
        elif operating_margin > 0.10:
            score += 5
        elif operating_margin < 0:
            score -= 15

        # ROA
        roa = metrics.get('roa', 0)
        if roa > 0.10:
            score += 15
        elif roa > 0.05:
            score += 10
        elif roa < 0.02:
            score -= 10

        return max(0, min(100, score))

    def _analyze_momentum(self, historical_data: pd.DataFrame, metrics: Dict[str, Any]) -> float:
        """Analyze price momentum and trends (0-100 score)."""
        score = 50

        try:
            if historical_data is None or len(historical_data) < 50:
                return score

            current_price = historical_data['Close'].iloc[-1]

            # 52-week performance
            week_52_high = metrics.get('52_week_high', current_price)
            week_52_low = metrics.get('52_week_low', current_price)

            if week_52_high > week_52_low:
                price_position = (current_price - week_52_low) / (week_52_high - week_52_low)
                if price_position > 0.8:
                    score += 10
                elif price_position < 0.2:
                    score -= 10

            # Trend analysis (simple moving averages)
            if len(historical_data) >= 200:
                sma_50 = historical_data['Close'].iloc[-50:].mean()
                sma_200 = historical_data['Close'].iloc[-200:].mean()

                if current_price > sma_50 > sma_200:
                    score += 15  # Strong uptrend
                elif current_price > sma_200:
                    score += 10
                elif current_price < sma_200:
                    score -= 10

            # Recent performance (last 3 months)
            if len(historical_data) >= 60:
                three_month_return = (current_price - historical_data['Close'].iloc[-60]) / historical_data['Close'].iloc[-60]
                if three_month_return > 0.15:
                    score += 10
                elif three_month_return < -0.15:
                    score -= 10

            # Beta (volatility)
            beta = metrics.get('beta', 1.0)
            if 0.8 <= beta <= 1.3:
                score += 5  # Moderate volatility is good for options

        except Exception as e:
            print(f"Error in momentum analysis: {e}")

        return max(0, min(100, score))

    def _calculate_overall_score(self, scores: Dict[str, float]) -> float:
        """Calculate weighted overall score."""
        overall = 0
        for category, weight in self.scoring_weights.items():
            overall += scores.get(category, 50) * weight
        return round(overall, 2)

    def _generate_recommendation(self, overall_score: float) -> str:
        """Generate recommendation based on overall score."""
        if overall_score >= 80:
            return "STRONG BUY - Excellent LEAPS candidate"
        elif overall_score >= 70:
            return "BUY - Good LEAPS candidate"
        elif overall_score >= 60:
            return "MODERATE BUY - Acceptable LEAPS candidate with some concerns"
        elif overall_score >= 50:
            return "HOLD - Mixed signals, consider alternatives"
        elif overall_score >= 40:
            return "CAUTIOUS - Significant concerns for long-term options"
        else:
            return "AVOID - Not recommended for LEAPS"

    def _identify_key_points(self, metrics: Dict[str, Any], scores: Dict[str, float]) -> Tuple[List[str], List[str]]:
        """Identify key strengths and concerns."""
        strengths = []
        concerns = []

        # Financial Strength
        if scores.get('financial_strength', 0) >= 70:
            strengths.append(f"Strong financial position (Debt/Equity: {metrics.get('debt_to_equity', 'N/A')})")
        elif scores.get('financial_strength', 0) < 50:
            concerns.append(f"Weak financial strength (Debt/Equity: {metrics.get('debt_to_equity', 'N/A')})")

        # Growth
        revenue_growth = metrics.get('revenue_growth', 0)
        if revenue_growth > 0.15:
            strengths.append(f"Strong revenue growth ({revenue_growth*100:.1f}%)")
        elif revenue_growth < 0:
            concerns.append(f"Declining revenue ({revenue_growth*100:.1f}%)")

        # Profitability
        profit_margin = metrics.get('profit_margin', 0)
        if profit_margin > 0.15:
            strengths.append(f"High profit margins ({profit_margin*100:.1f}%)")
        elif profit_margin < 0.05:
            concerns.append(f"Low profit margins ({profit_margin*100:.1f}%)")

        # Valuation
        pe_ratio = metrics.get('pe_ratio', 0)
        if 10 < pe_ratio < 20:
            strengths.append(f"Attractive valuation (P/E: {pe_ratio:.1f})")
        elif pe_ratio > 40:
            concerns.append(f"High valuation (P/E: {pe_ratio:.1f})")

        # ROE
        roe = metrics.get('roe', 0)
        if roe > 0.20:
            strengths.append(f"Excellent return on equity ({roe*100:.1f}%)")
        elif roe < 0.10:
            concerns.append(f"Low return on equity ({roe*100:.1f}%)")

        return strengths, concerns

    def _generate_summary(self, metrics: Dict[str, Any], results: Dict[str, Any]) -> str:
        """Generate executive summary."""
        company = metrics.get('company_name', 'Unknown')
        sector = metrics.get('sector', 'Unknown')
        score = results['overall_score']
        recommendation = results['recommendation']

        summary = f"{company} ({sector}) scores {score}/100 for LEAPS suitability.\n"
        summary += f"Recommendation: {recommendation}\n\n"

        if results['strengths']:
            summary += "Key Strengths:\n"
            for strength in results['strengths'][:3]:
                summary += f"  • {strength}\n"

        if results['concerns']:
            summary += "\nKey Concerns:\n"
            for concern in results['concerns'][:3]:
                summary += f"  • {concern}\n"

        return summary

    def _detailed_criteria_analysis(self, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Provide detailed analysis of key LEAPS criteria."""
        return {
            'time_horizon': {
                'suitable_for_leaps': True,
                'note': 'LEAPS are long-term options (1-3 years). Company should have stable, growing fundamentals.'
            },
            'financial_stability': {
                'debt_to_equity': metrics.get('debt_to_equity', 'N/A'),
                'current_ratio': metrics.get('current_ratio', 'N/A'),
                'assessment': self._assess_stability(metrics)
            },
            'growth_trajectory': {
                'revenue_growth': f"{metrics.get('revenue_growth', 0)*100:.2f}%",
                'earnings_growth': f"{metrics.get('earnings_growth', 0)*100:.2f}%",
                'assessment': self._assess_growth(metrics)
            },
            'valuation': {
                'pe_ratio': metrics.get('pe_ratio', 'N/A'),
                'peg_ratio': metrics.get('peg_ratio', 'N/A'),
                'price_to_book': metrics.get('price_to_book', 'N/A'),
                'assessment': self._assess_valuation(metrics)
            },
            'profitability': {
                'profit_margin': f"{metrics.get('profit_margin', 0)*100:.2f}%",
                'roe': f"{metrics.get('roe', 0)*100:.2f}%",
                'roa': f"{metrics.get('roa', 0)*100:.2f}%",
                'assessment': self._assess_profitability(metrics)
            }
        }

    def _assess_stability(self, metrics: Dict[str, Any]) -> str:
        """Assess financial stability."""
        debt_to_equity = metrics.get('debt_to_equity', 100)
        if debt_to_equity < 30:
            return "Excellent - Very low debt levels"
        elif debt_to_equity < 50:
            return "Good - Manageable debt"
        elif debt_to_equity < 100:
            return "Moderate - Average debt levels"
        else:
            return "Concerning - High debt levels"

    def _assess_growth(self, metrics: Dict[str, Any]) -> str:
        """Assess growth potential."""
        revenue_growth = metrics.get('revenue_growth', 0)
        earnings_growth = metrics.get('earnings_growth', 0)

        if revenue_growth > 0.15 and earnings_growth > 0.15:
            return "Excellent - Strong growth in both revenue and earnings"
        elif revenue_growth > 0.10 or earnings_growth > 0.10:
            return "Good - Solid growth trajectory"
        elif revenue_growth > 0:
            return "Moderate - Positive but slow growth"
        else:
            return "Concerning - Declining or stagnant growth"

    def _assess_valuation(self, metrics: Dict[str, Any]) -> str:
        """Assess valuation."""
        pe_ratio = metrics.get('pe_ratio', 0)
        peg_ratio = metrics.get('peg_ratio', 2.0)

        if 10 < pe_ratio < 20 and peg_ratio < 1.5:
            return "Excellent - Attractively valued with growth"
        elif pe_ratio < 25:
            return "Good - Reasonable valuation"
        elif pe_ratio < 35:
            return "Moderate - Slightly expensive"
        else:
            return "Concerning - High valuation"

    def _assess_profitability(self, metrics: Dict[str, Any]) -> str:
        """Assess profitability."""
        profit_margin = metrics.get('profit_margin', 0)
        roe = metrics.get('roe', 0)

        if profit_margin > 0.20 and roe > 0.20:
            return "Excellent - Highly profitable"
        elif profit_margin > 0.15 or roe > 0.15:
            return "Good - Strong profitability"
        elif profit_margin > 0.10:
            return "Moderate - Adequate profitability"
        else:
            return "Concerning - Low profitability"
