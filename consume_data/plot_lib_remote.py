import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.colors import ListedColormap
import matplotlib.pyplot as plt


import matplotlib.ticker as ticker

def format_currency_axis(ax, currency="$", axis="y"):
    """Format an axis with human-readable currency suffixes (K, M, B)."""
    def _formatter(val, _):
        sign = "-" if val < 0 else ""
        abs_val = abs(val)
        if abs_val >= 1e9:
            return f"{sign}{currency}{abs_val / 1e9:.1f}B"
        elif abs_val >= 1e6:
            return f"{sign}{currency}{abs_val / 1e6:.1f}M"
        elif abs_val >= 1e3:
            return f"{sign}{currency}{abs_val / 1e3:.0f}K"
        return f"{sign}{currency}{abs_val:,.0f}"

    target_axis = ax.yaxis if axis == "y" else ax.xaxis
    target_axis.set_major_formatter(ticker.FuncFormatter(_formatter))


def set_color_map(color_list):
    """
    Display and register a custom color palette for use in plots.

    This helper function creates a ListedColormap object from a given list
    of color hex codes, displays the palette visually using seaborn, and 
    returns the corresponding Matplotlib colormap object for reuse in 
    other plotting functions.

    Args:
        color_list (list[str]):
            A list of color hex strings (e.g. ["#A5D7E8", "#576CBC", "#19376D"]).

    Returns:
        matplotlib.colors.ListedColormap:
            A Matplotlib ListedColormap object constructed from the input colors.
war
    Example:
        >>> bluish_color_list = ["#A5D7E8", "#576CBC", "#19376D", "#0b2447"]
        >>> cmap_custom = set_color_map(bluish_color_list)
        >>> # Use cmap_custom in your plot
        >>> plt.scatter(x, y, c=z, cmap=cmap_custom)
    
    Notes:
        - The function prints and displays the color palette for quick visual reference.
        - Designed for use in notebooks and visualization utilities.
    """
    cmap_custom = ListedColormap(color_list)
    print("Notebook Color Schema:")
    sns.palplot(sns.color_palette(color_list))
    plt.show()
    return cmap_custom


# â reusable color themes
bluish_color_list = ["#A5D7E8", "#576CBC", "#19376D", "#0b2447"]
warm_color_list   = ["#F6C90E", "#F45B69", "#C92C6D", "#7B1E7A"]


def analyze_bins(data, bins=None, binwidth=None):
    """
    Analyze histogram bins and binwidth given numeric data.

    Parameters
    ----------
    data : list or array-like
        Numeric data for which you want to analyze the histogram.

    bins : int, optional
        The number of bins (intervals) to divide the range into.
        If given, 'binwidth' is computed automatically.

    binwidth : float, optional
        The desired width of each bin.
        If given, 'bins' is computed automatically.

    Notes
    -----
    - 'bins' choice is often trial and error.
    - You can approach it two ways:
        1. Divide the range by small integers (3, 5, 7...) â coarser summary.
        2. Multiply the range by small integers (1, 2, 3...) â finer detail.
    """

    data_min, data_max = min(data), max(data)
    data_range = data_max - data_min

    if (bins is None) and (binwidth is None):
        raise ValueError("Please provide either 'bins' or 'binwidth'.")
    if (bins is not None) and (binwidth is not None):
        raise ValueError("Please provide only one: 'bins' OR 'binwidth', not both.")

    if bins is not None:
        binwidth = data_range / bins
    else:
        bins = int(data_range / binwidth)

    print("ð Histogram Bin Analysis")
    print("-------------------------")
    print(f"Min value     : {data_min}")
    print(f"Max value     : {data_max}")
    print(f"Range         : {data_range}")
    print(f"Number of bins: {bins}")
    print(f"Bin width     : {round(binwidth, 3)}")

  
    # ð¹ Suggested trial bins (multiplying approach)
    print("\nð§© Suggested bins (Multiply the range):")
    for multiplier in [1, 2, 3]:
        suggested_bins = int(data_range * multiplier)
        print(f"  - rangeÃ{multiplier:<2} â {suggested_bins} bins (width â {round(data_range/suggested_bins, 2)})")

    return bins, binwidth




def sns_countplot_pairs(
    data_df,
    feature,
    hue="set",
    title="title here",
    figsize=(7, 4),
    width=0.5
):
    """
    Also refer to plot_pivot_pairs

    Plot grouped categorical counts using Seaborn's countplot.

    This function creates a side-by-side bar chart (pairs of bars)
    to compare category frequencies across groups (e.g., 'train' vs 'test',
    'male' vs 'female'). It is called *pairs* because each category on the x-axis
    is represented by paired bars â one for each hue level.

    This visualization is particularly useful in **machine learning workflows**
    to compare feature distributions between training and testing datasets,
    ensuring that both subsets are representative and not biased.
    It can also be applied to other comparative analyses such as A/B tests,
    demographic splits, or experimental group comparisons.

    Parameters
    ----------
    data_df : pandas.DataFrame
        The input DataFrame containing the categorical data to visualize.
    feature : str
        The column name to display on the x-axis.
    title : str
        The title of the plot.
    hue : str, default "set"
        The column used to create grouped bars (color-coded by hue levels).

        In Seaborn, the `hue` parameter splits data by a categorical variable
        and assigns different colors to each subgroup. It effectively adds a 
        third dimension to the plot â allowing comparisons across both the 
        main category (`x`) and subgroup (`hue`). For example, if `x="Sex"` 
        and `hue="set"`, each gender will display two bars side by side, 
        representing 'train' and 'test' groups.
    figsize : tuple, default (7, 4)
        Figure size in inches, passed to Matplotlibâs `plt.subplots`.
    width : float, default 0.5
        Width of the bars in the Seaborn countplot.

    Notes
    -----
    - This function is generic and can be used for any dataset with a categorical
      feature and a grouping variable.
    - In machine learning, use it to visually validate train/test splits or
      compare categorical feature distributions between datasets.
    - In analytics, it works well for visualizing counts across demographic
      groups or experimental conditions.

    Example
    -------
    >>> sns_countplot_pairs(df, feature="Sex", title="Passenger Distribution", hue="set")
    """

    f, ax = plt.subplots(1, 1, figsize=figsize)
    sns.countplot(
        x=feature,
        data=data_df,
        hue=hue,
        ax=ax,
        palette=bluish_color_list[:2],
        width=width
    )
    plt.grid(color="black", linestyle="-.", linewidth=0.5, axis="y", which="major")
    ax.set_title(f"{title}")
    plt.show()


def plot_pivot_pairs(pivot_df,
                     title="title here",
                     legend_title="legend_title here",
                     figsize=(7,4),
                     width=0.5):
    """
    Also refer to sns_countplot_pairs

    This is similar to sns_countplot_pairs but this is using
    matplotlib.pyplot.

    Andy: You have to master this pivot_df. You need to understand the
    mechanics of groupby and pivot well to get pivot_df! Know this!
    
    """
    f,ax = plt.subplots(1,1,figsize=figsize)
    pivot_df.plot(
                    kind='bar',
                    ax=ax,
                    width=width,
                    color=bluish_color_list[:len(pivot_df.columns)]
    )
    ax.set_title(f"{title}")

    # â Set legend title
    ax.legend(title=f"{legend_title}")
    # ð rotate x-axis tick labels
    ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
    plt.grid(color="black", linestyle="-.", linewidth=0.5, axis="y", which="major")
    plt.show()



def sns_histplot_pairs(data_df,feature,hue="set",bins=25,title="title here",figsize=(7,4)):
    """
    Also refer to plot_hist_pairs
    """
    fig,ax = plt.subplots(1,1,figsize=figsize)

    for i,h in enumerate(data_df[hue].unique()):
        g = sns.histplot(data_df.loc[data_df[hue]==h,feature],
                            ax=ax,
                            bins=bins,
                            color=bluish_color_list[i]
                        )
    g.set_title(title)
    plt.show()


def plot_hist_pairs(data_df,feature,hue="set",bins=25,title="title here",title_legend="title legend here",figsize=(7,4)):
    """
    Also refer to sns_histplot_pairs
    """
    fig,ax = plt.subplots(1,1,figsize=figsize)

    for i,h in enumerate(data_df[hue].unique()):
        ax.hist(data_df.loc[data_df[hue]==h,feature],
                bins=bins,
                edgecolor='black',
                color=bluish_color_list[i],
                label=h
            )

    ax.set_title(f"{title}")
    #ax.legend(title="Set")
    ax.legend(title=title_legend)
    ax.set_xlabel('Age')
    ax.set_ylabel('Frequency')
    fig.tight_layout()
    plt.show()
