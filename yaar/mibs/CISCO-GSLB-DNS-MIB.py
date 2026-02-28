# SNMP MIB module (CISCO-GSLB-DNS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GSLB-DNS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:11 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(CiscoGslbAnswerAdminState,
 CiscoGslbAnswerStatus,
 CiscoGslbAnswerType,
 CiscoGslbBalanceMethod) = mibBuilder.importSymbols(
    "CISCO-GSLB-TC-MIB",
    "CiscoGslbAnswerAdminState",
    "CiscoGslbAnswerStatus",
    "CiscoGslbAnswerType",
    "CiscoGslbBalanceMethod")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressDNS,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressDNS",
    "InetAddressPrefixLength",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(sysName,) = mibBuilder.importSymbols(
    "SNMPv2-MIB",
    "sysName")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoGslbDnsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595)
)
if mibBuilder.loadTexts:
    ciscoGslbDnsMIB.setRevisions(
        ("2007-04-09 00:00",
         "2006-11-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGslbDnsMIB.setLastUpdated("200704090000Z")
if mibBuilder.loadTexts:
    ciscoGslbDnsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGslbDnsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoGslbDnsMIB.setDescription("The MIB defines objects for status and statistics information of DNS related operations of Global Server Load Balancer(GSLB). The MIB defines objects for global statistical information like DNS queries received, DNS responses sent, etc. Further it defines objects for answer, answer group, domain list, source address list, proximity rule and DNS rule statistics. It also defines related notifications. Acronyms and terminology: DNS : Domain Name System (RFC1035) D-proxy : Local DNS name server of the client. Answer : Refers to resources to which the GSLB device resolves DNS requests that it receives. There are three possible types of answers: Virtual IP (VIP) : Addresses associated with a server load balancer device, a web server, a cache, etc. Name Server (NS) : Configured DNS name server on the network that can answer queries that the GSLB device can not resolve. Content Routing Agent (CRA) : A device which uses a resolution process called DNS race to send identical and simultaneous responses back to a client D-proxy for proximity determination. Answer group : A logical grouping of answers. It is a set of virtual IP address (VIP), name server (NS), or content routing agent (CRA) addresses from which an individual answer is selected and used to reply to a content request. Answers are grouped together as resource pools. The GSLB device, using one of a number of available balance methods, can choose the most appropriate resource to serve each user request from the answers in an answer group. Balance method : A balance method is an algorithm for selecting the best server for replying to a DNS query. Domain list : A collection of domain names for Internet or intranet resources that have been delegated to the GSLB device for DNS query responses. Domain lists either contain complete domain names or regular expression that specifies a pattern by which the GSLB device matches incoming DNS requests. Source address list : A collection of IP addresses or address blocks meant to hold information about known D-proxies. This information is used by the GSLB device while answering DNS queries. DNS rule : A rule which controls the operation of GSLB device. It identifies the actions to be performed by the GSLB device when it receives a DNS request from a known source (a member of a source address list) for a known domain (a member of a domain list) by specifying which response (answer) is to be given to the requesting D-proxy and how that answer is chosen. Proximity : Refers to the distance or delay, in terms of network topology and not geographic distance, between the requesting client D-proxy and the resources corresponding to that request. Proximity probing : To respond to DNS requests with the most proximate answers, the GSLB device communicates with a probing device located in each proximity zone to gather round-trip time (RTT) metric information measured between the requesting client D-proxy and the zone. The GSLB device then directs client requests to an available resource with the lowest RTT value. Proximity subsystem : Component within the GSLB device responsible for proximity determination. Clause : A clause specifies that a particular answer group serve the request and a specific balance method be used to select the best resource from that answer group. Boomerang server : A method of proximity routing used by GSLB device with CRAs. It is also known as DNS race. The boomerang method is based on the concept that instantaneous proximity can be determined if a CRA within each data center sends a DNS A-record (IP address) at the exact same time to the requesting D-proxy. This gives all CRAs a chance at resolving a client request and allows for proximity to be determined without probing the client D-proxy. Whichever DNS A-record is received first by the D-proxy is, by default, considered to be the most proximate. For the GSLB device to initiate a DNS race, it needs to establish the following two pieces of information for each CRA: (a) The delay between the GSLB device and each of the CRAs in each data center. With this data, the GSLB device computes how long to delay the race from each data center, so that each CRA starts the race simultaneously. (b) The online status of the CRAs. With this data, the GSLB device knows not to forward requests to any CRA that is not responding. The boomerang server on the GSLB device gathers this information by sending keepalive messages at predetermined intervals. The boomerang server uses this data, along with the IP addresses of the CRAs, to request the exact start time of the DNS race. If the CRA response is to be accepted by the D-proxy, each CRA must spoof the IP address of the GSLB device to which the original DNS request was sent.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGslbDnsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGslbDnsMIBNotifs = _CiscoGslbDnsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 0)
)
_CiscoGslbDnsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGslbDnsMIBObjects = _CiscoGslbDnsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1)
)
_CgdNotifControl_ObjectIdentity = ObjectIdentity
cgdNotifControl = _CgdNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 1)
)


class _CgdDnsClauseNotifEnable_Type(TruthValue):
    """Custom type cgdDnsClauseNotifEnable based on TruthValue"""
    defaultValue = 2


_CgdDnsClauseNotifEnable_Type.__name__ = "TruthValue"
_CgdDnsClauseNotifEnable_Object = MibScalar
cgdDnsClauseNotifEnable = _CgdDnsClauseNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 1, 1),
    _CgdDnsClauseNotifEnable_Type()
)
cgdDnsClauseNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgdDnsClauseNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsClauseNotifEnable.setDescription("This object is used for administratively enabling/disabling the ciscoGslbDnsEventClause notification.")


class _CgdDnsAnswerNotifEnable_Type(TruthValue):
    """Custom type cgdDnsAnswerNotifEnable based on TruthValue"""
    defaultValue = 2


_CgdDnsAnswerNotifEnable_Type.__name__ = "TruthValue"
_CgdDnsAnswerNotifEnable_Object = MibScalar
cgdDnsAnswerNotifEnable = _CgdDnsAnswerNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 1, 2),
    _CgdDnsAnswerNotifEnable_Type()
)
cgdDnsAnswerNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgdDnsAnswerNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsAnswerNotifEnable.setDescription("This object is used for administratively enabling/disabling the ciscoGslbAnswerEventStatusChange notification.")
_CgdNotifObjects_ObjectIdentity = ObjectIdentity
cgdNotifObjects = _CgdNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 2)
)
_CgdAnswerPrevStatus_Type = CiscoGslbAnswerStatus
_CgdAnswerPrevStatus_Object = MibScalar
cgdAnswerPrevStatus = _CgdAnswerPrevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 2, 1),
    _CgdAnswerPrevStatus_Type()
)
cgdAnswerPrevStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgdAnswerPrevStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerPrevStatus.setDescription("This object is used for sending the value of cgdAnswerStatus before transitioning to new state.")
_CgdGlobal_ObjectIdentity = ObjectIdentity
cgdGlobal = _CgdGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3)
)
_CgdTotalDomains_Type = Unsigned32
_CgdTotalDomains_Object = MibScalar
cgdTotalDomains = _CgdTotalDomains_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 1),
    _CgdTotalDomains_Type()
)
cgdTotalDomains.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalDomains.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalDomains.setDescription("This object specifies the total number of domains configured. The value of this object corresponds to the number of entries in the cgdDomainTable.")
_CgdTotalDomainLists_Type = Unsigned32
_CgdTotalDomainLists_Object = MibScalar
cgdTotalDomainLists = _CgdTotalDomainLists_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 2),
    _CgdTotalDomainLists_Type()
)
cgdTotalDomainLists.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalDomainLists.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalDomainLists.setDescription("This object specifies the total number of domain lists configured. The value of this object corresponds to the number of entries in the cgdDomainListTable.")
_CgdTotalSourceAddresses_Type = Unsigned32
_CgdTotalSourceAddresses_Object = MibScalar
cgdTotalSourceAddresses = _CgdTotalSourceAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 3),
    _CgdTotalSourceAddresses_Type()
)
cgdTotalSourceAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalSourceAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalSourceAddresses.setDescription("This object specifies the total number of source addresses configured. The value of this object corresponds to the number of entries in the cgdSourceAddressTable.")
_CgdTotalSourceAddressLists_Type = Unsigned32
_CgdTotalSourceAddressLists_Object = MibScalar
cgdTotalSourceAddressLists = _CgdTotalSourceAddressLists_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 4),
    _CgdTotalSourceAddressLists_Type()
)
cgdTotalSourceAddressLists.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalSourceAddressLists.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalSourceAddressLists.setDescription("This object specifies the total number of source address lists configured. The value of this object corresponds to the number of entries in the cgdSourceAddressListTable.")
_CgdTotalAnswers_Type = Unsigned32
_CgdTotalAnswers_Object = MibScalar
cgdTotalAnswers = _CgdTotalAnswers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 5),
    _CgdTotalAnswers_Type()
)
cgdTotalAnswers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalAnswers.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalAnswers.setDescription("This object specifies the total number of answers configured. The value of this object corresponds to the number of entries in the cgdAnswerTable.")
_CgdTotalAnswerGroups_Type = Unsigned32
_CgdTotalAnswerGroups_Object = MibScalar
cgdTotalAnswerGroups = _CgdTotalAnswerGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 6),
    _CgdTotalAnswerGroups_Type()
)
cgdTotalAnswerGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalAnswerGroups.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalAnswerGroups.setDescription("This object specifies the total number of answer groups configured. The value of this object corresponds to the number of entries in the cgdAnswerGroupTable.")
_CgdTotalRules_Type = Unsigned32
_CgdTotalRules_Object = MibScalar
cgdTotalRules = _CgdTotalRules_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 7),
    _CgdTotalRules_Type()
)
cgdTotalRules.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdTotalRules.setStatus("current")
if mibBuilder.loadTexts:
    cgdTotalRules.setDescription("This object specifies the total number of DNS rules configured. The value of this object corresponds to the number of entries in the cgdDnsRuleTable.")


class _CgdAnsTrapRateLimit_Type(Unsigned32):
    """Custom type cgdAnsTrapRateLimit based on Unsigned32"""
    defaultValue = 25

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgdAnsTrapRateLimit_Type.__name__ = "Unsigned32"
_CgdAnsTrapRateLimit_Object = MibScalar
cgdAnsTrapRateLimit = _CgdAnsTrapRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 8),
    _CgdAnsTrapRateLimit_Type()
)
cgdAnsTrapRateLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnsTrapRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnsTrapRateLimit.setUnits("traps per minute")
if mibBuilder.loadTexts:
    cgdAnsTrapRateLimit.setDescription("This object specifies the maximum rate at which the ciscoGslbAnswerEventStatusChange notifications can be sent.")


class _CgdDnsClauseTrapRateLimit_Type(Unsigned32):
    """Custom type cgdDnsClauseTrapRateLimit based on Unsigned32"""
    defaultValue = 25

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgdDnsClauseTrapRateLimit_Type.__name__ = "Unsigned32"
_CgdDnsClauseTrapRateLimit_Object = MibScalar
cgdDnsClauseTrapRateLimit = _CgdDnsClauseTrapRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 3, 9),
    _CgdDnsClauseTrapRateLimit_Type()
)
cgdDnsClauseTrapRateLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsClauseTrapRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsClauseTrapRateLimit.setUnits("traps per minute")
if mibBuilder.loadTexts:
    cgdDnsClauseTrapRateLimit.setDescription("This object specifies the maximum rate at which the ciscoGslbDnsEventClause notifications can be sent.")
_CgdGlobalStats_ObjectIdentity = ObjectIdentity
cgdGlobalStats = _CgdGlobalStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4)
)
_CgdDnsRcvdQueries_Type = Counter32
_CgdDnsRcvdQueries_Object = MibScalar
cgdDnsRcvdQueries = _CgdDnsRcvdQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 1),
    _CgdDnsRcvdQueries_Type()
)
cgdDnsRcvdQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsRcvdQueries.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRcvdQueries.setUnits("queries")
if mibBuilder.loadTexts:
    cgdDnsRcvdQueries.setDescription("This object specifies the number of DNS queries received.")
_CgdDnsRcvdHostAddrQueries_Type = Counter32
_CgdDnsRcvdHostAddrQueries_Object = MibScalar
cgdDnsRcvdHostAddrQueries = _CgdDnsRcvdHostAddrQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 2),
    _CgdDnsRcvdHostAddrQueries_Type()
)
cgdDnsRcvdHostAddrQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsRcvdHostAddrQueries.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRcvdHostAddrQueries.setUnits("queries")
if mibBuilder.loadTexts:
    cgdDnsRcvdHostAddrQueries.setReference("RFC1035 section 3.2.3.")
if mibBuilder.loadTexts:
    cgdDnsRcvdHostAddrQueries.setDescription("This object specifies the number of DNS queries with QTYPE value 1(A) or 255(*) received.")
_CgdDnsUnmatchedQueries_Type = Counter32
_CgdDnsUnmatchedQueries_Object = MibScalar
cgdDnsUnmatchedQueries = _CgdDnsUnmatchedQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 3),
    _CgdDnsUnmatchedQueries_Type()
)
cgdDnsUnmatchedQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsUnmatchedQueries.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsUnmatchedQueries.setUnits("queries")
if mibBuilder.loadTexts:
    cgdDnsUnmatchedQueries.setDescription("This object specifies the number of DNS queries received for which no answer could be found.")
_CgdDnsDroppedQueries_Type = Counter32
_CgdDnsDroppedQueries_Object = MibScalar
cgdDnsDroppedQueries = _CgdDnsDroppedQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 4),
    _CgdDnsDroppedQueries_Type()
)
cgdDnsDroppedQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsDroppedQueries.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsDroppedQueries.setUnits("queries")
if mibBuilder.loadTexts:
    cgdDnsDroppedQueries.setDescription("This object specifies the number of DNS queries dropped.")
_CgdNSFwdSentQueries_Type = Counter32
_CgdNSFwdSentQueries_Object = MibScalar
cgdNSFwdSentQueries = _CgdNSFwdSentQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 5),
    _CgdNSFwdSentQueries_Type()
)
cgdNSFwdSentQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdNSFwdSentQueries.setStatus("current")
if mibBuilder.loadTexts:
    cgdNSFwdSentQueries.setUnits("queries")
if mibBuilder.loadTexts:
    cgdNSFwdSentQueries.setDescription("This object specifies the number of queries forwarded to an external DNS name server for resolution.")
_CgdNSFwdRcvdResps_Type = Counter32
_CgdNSFwdRcvdResps_Object = MibScalar
cgdNSFwdRcvdResps = _CgdNSFwdRcvdResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 6),
    _CgdNSFwdRcvdResps_Type()
)
cgdNSFwdRcvdResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdNSFwdRcvdResps.setStatus("current")
if mibBuilder.loadTexts:
    cgdNSFwdRcvdResps.setUnits("responses")
if mibBuilder.loadTexts:
    cgdNSFwdRcvdResps.setDescription("This object specifies the number of responses received for queries that were forwarded to an external DNS name server for resolution.")
_CgdBoomServSentReqs_Type = Counter32
_CgdBoomServSentReqs_Object = MibScalar
cgdBoomServSentReqs = _CgdBoomServSentReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 7),
    _CgdBoomServSentReqs_Type()
)
cgdBoomServSentReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdBoomServSentReqs.setStatus("current")
if mibBuilder.loadTexts:
    cgdBoomServSentReqs.setUnits("requests")
if mibBuilder.loadTexts:
    cgdBoomServSentReqs.setDescription("This object specifies the number of requests sent by the Boomerang server to initiate a DNS race.")
_CgdProxLkupSentReqs_Type = Counter32
_CgdProxLkupSentReqs_Object = MibScalar
cgdProxLkupSentReqs = _CgdProxLkupSentReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 8),
    _CgdProxLkupSentReqs_Type()
)
cgdProxLkupSentReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdProxLkupSentReqs.setStatus("current")
if mibBuilder.loadTexts:
    cgdProxLkupSentReqs.setUnits("requests")
if mibBuilder.loadTexts:
    cgdProxLkupSentReqs.setDescription("This object specifies the number of proximity lookup requests sent to the proximity subsystem.")
_CgdProxLkupRcvdResps_Type = Counter32
_CgdProxLkupRcvdResps_Object = MibScalar
cgdProxLkupRcvdResps = _CgdProxLkupRcvdResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 9),
    _CgdProxLkupRcvdResps_Type()
)
cgdProxLkupRcvdResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdProxLkupRcvdResps.setStatus("current")
if mibBuilder.loadTexts:
    cgdProxLkupRcvdResps.setUnits("responses")
if mibBuilder.loadTexts:
    cgdProxLkupRcvdResps.setDescription("This object specifies the number of proximity lookup responses received from the proximity subsystem.")
_CgdDnsQueryRateCurrent_Type = Gauge32
_CgdDnsQueryRateCurrent_Object = MibScalar
cgdDnsQueryRateCurrent = _CgdDnsQueryRateCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 10),
    _CgdDnsQueryRateCurrent_Type()
)
cgdDnsQueryRateCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsQueryRateCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsQueryRateCurrent.setUnits("requests per second")
if mibBuilder.loadTexts:
    cgdDnsQueryRateCurrent.setDescription("This object specifies the current rate at which DNS queries are being received.")
_CgdDnsQueryRatePeak_Type = Unsigned32
_CgdDnsQueryRatePeak_Object = MibScalar
cgdDnsQueryRatePeak = _CgdDnsQueryRatePeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 11),
    _CgdDnsQueryRatePeak_Type()
)
cgdDnsQueryRatePeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsQueryRatePeak.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsQueryRatePeak.setUnits("requests per second")
if mibBuilder.loadTexts:
    cgdDnsQueryRatePeak.setDescription("This object specifies the peak rate at which DNS queries have been received.")
_CgdDnsUdpSrcPortErrs_Type = Counter32
_CgdDnsUdpSrcPortErrs_Object = MibScalar
cgdDnsUdpSrcPortErrs = _CgdDnsUdpSrcPortErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 12),
    _CgdDnsUdpSrcPortErrs_Type()
)
cgdDnsUdpSrcPortErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsUdpSrcPortErrs.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsUdpSrcPortErrs.setUnits("errors")
if mibBuilder.loadTexts:
    cgdDnsUdpSrcPortErrs.setDescription("This object specifies the number of DNS queries received with UDP source port value as zero.")
_CgdDnsTcpSrcPortErrs_Type = Counter32
_CgdDnsTcpSrcPortErrs_Object = MibScalar
cgdDnsTcpSrcPortErrs = _CgdDnsTcpSrcPortErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 13),
    _CgdDnsTcpSrcPortErrs_Type()
)
cgdDnsTcpSrcPortErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsTcpSrcPortErrs.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsTcpSrcPortErrs.setUnits("errors")
if mibBuilder.loadTexts:
    cgdDnsTcpSrcPortErrs.setDescription("This object specifies the number of DNS queries received with TCP source port value as zero.")
_CgdDnsPollSockErrs_Type = Counter32
_CgdDnsPollSockErrs_Object = MibScalar
cgdDnsPollSockErrs = _CgdDnsPollSockErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 14),
    _CgdDnsPollSockErrs_Type()
)
cgdDnsPollSockErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsPollSockErrs.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsPollSockErrs.setUnits("errors")
if mibBuilder.loadTexts:
    cgdDnsPollSockErrs.setDescription("The value of this object is the sum of socket errors, of all the gslb processes running on the gslb device. Examples of socket errors: Connection refused, No route to host, Communication error on send, Protocol not available, Network is unreachable.")
_CgdDroppedAnsNotifs_Type = Unsigned32
_CgdDroppedAnsNotifs_Object = MibScalar
cgdDroppedAnsNotifs = _CgdDroppedAnsNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 15),
    _CgdDroppedAnsNotifs_Type()
)
cgdDroppedAnsNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDroppedAnsNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cgdDroppedAnsNotifs.setUnits("traps")
if mibBuilder.loadTexts:
    cgdDroppedAnsNotifs.setDescription("The value of this object is the total number of ciscoGslbAnswerEventStatusChange notifications dropped since the network management portion of the system was last re-initialized. These notifications are dropped when the limit configured in cgdAnsTrapRateLimit is reached.")
_CgdDroppedDnsClauseNotifs_Type = Unsigned32
_CgdDroppedDnsClauseNotifs_Object = MibScalar
cgdDroppedDnsClauseNotifs = _CgdDroppedDnsClauseNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 4, 16),
    _CgdDroppedDnsClauseNotifs_Type()
)
cgdDroppedDnsClauseNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDroppedDnsClauseNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cgdDroppedDnsClauseNotifs.setUnits("traps")
if mibBuilder.loadTexts:
    cgdDroppedDnsClauseNotifs.setDescription("The value of this object is the total number of ciscoGslbDnsEventClause notifications dropped since the network management portion of the system was last re-initialized. These notifications are dropped when the limit configured in cgdDnsClauseTrapRateLimit is reached.")
_CgdAnswer_ObjectIdentity = ObjectIdentity
cgdAnswer = _CgdAnswer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5)
)
_CgdAnswerGroupTable_Object = MibTable
cgdAnswerGroupTable = _CgdAnswerGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cgdAnswerGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupTable.setDescription("This table is used to configure answer groups. This table consists a list of answer groups that are configured and the number of hits on that answer.")
_CgdAnswerGroupEntry_Object = MibTableRow
cgdAnswerGroupEntry = _CgdAnswerGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1, 1)
)
cgdAnswerGroupEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdAnswerGroupName"),
)
if mibBuilder.loadTexts:
    cgdAnswerGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupEntry.setDescription("Each entry contains answer group specific statistics. Entries can be added/deleted by administrator action.")


class _CgdAnswerGroupName_Type(SnmpAdminString):
    """Custom type cgdAnswerGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgdAnswerGroupName_Type.__name__ = "SnmpAdminString"
_CgdAnswerGroupName_Object = MibTableColumn
cgdAnswerGroupName = _CgdAnswerGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1, 1, 1),
    _CgdAnswerGroupName_Type()
)
cgdAnswerGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdAnswerGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupName.setDescription("This object specifies the name given uniquely for an answer group.")
_CgdAnswerGroupType_Type = CiscoGslbAnswerType
_CgdAnswerGroupType_Object = MibTableColumn
cgdAnswerGroupType = _CgdAnswerGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1, 1, 2),
    _CgdAnswerGroupType_Type()
)
cgdAnswerGroupType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerGroupType.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupType.setDescription("This object specifies the type of answers contained in this answer group. The value of this object can not be modified when cgdAnswerGroupRowStatus is 'active'. This object is mandatory for a row creation.")
_CgdAnswerGroupHits_Type = Counter32
_CgdAnswerGroupHits_Object = MibTableColumn
cgdAnswerGroupHits = _CgdAnswerGroupHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1, 1, 3),
    _CgdAnswerGroupHits_Type()
)
cgdAnswerGroupHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerGroupHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdAnswerGroupHits.setDescription("This object specifies the number of times the answers in this group were sent as a reply for a DNS query since the GSLB device was last started.")


class _CgdAnswerGroupStorageType_Type(StorageType):
    """Custom type cgdAnswerGroupStorageType based on StorageType"""
    defaultValue = 3


_CgdAnswerGroupStorageType_Type.__name__ = "StorageType"
_CgdAnswerGroupStorageType_Object = MibTableColumn
cgdAnswerGroupStorageType = _CgdAnswerGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1, 1, 4),
    _CgdAnswerGroupStorageType_Type()
)
cgdAnswerGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdAnswerGroupRowStatus_Type = RowStatus
_CgdAnswerGroupRowStatus_Object = MibTableColumn
cgdAnswerGroupRowStatus = _CgdAnswerGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 1, 1, 5),
    _CgdAnswerGroupRowStatus_Type()
)
cgdAnswerGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGroupRowStatus.setDescription("This object is used to create/delete an entry in the cgdAnswerGroupTable")
_CgdAnswerTable_Object = MibTable
cgdAnswerTable = _CgdAnswerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cgdAnswerTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerTable.setDescription("This table is used to configure the answers. This table contains the configurable parameters for an answer as well as the statistics for each answer.")
_CgdAnswerEntry_Object = MibTableRow
cgdAnswerEntry = _CgdAnswerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1)
)
cgdAnswerEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdAnswerId"),
)
if mibBuilder.loadTexts:
    cgdAnswerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerEntry.setDescription("Each entry contains answer specific statistics and status information. Entries can be added/deleted/modified by administrator action. The following objects are mandatory for a row creation: cgdAnswerType cgdAnswerAddress")


class _CgdAnswerId_Type(Unsigned32):
    """Custom type cgdAnswerId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgdAnswerId_Type.__name__ = "Unsigned32"
_CgdAnswerId_Object = MibTableColumn
cgdAnswerId = _CgdAnswerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 1),
    _CgdAnswerId_Type()
)
cgdAnswerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdAnswerId.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerId.setDescription("This object uniquely identifies an answer.")
_CgdAnswerType_Type = CiscoGslbAnswerType
_CgdAnswerType_Object = MibTableColumn
cgdAnswerType = _CgdAnswerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 2),
    _CgdAnswerType_Type()
)
cgdAnswerType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerType.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerType.setDescription("This object specifies the type value for the answer. The value of this object can not be modified when cgdAnswerRowStatus is 'active'.")


class _CgdAnswerAddressType_Type(InetAddressType):
    """Custom type cgdAnswerAddressType based on InetAddressType"""
    defaultValue = 1


_CgdAnswerAddressType_Type.__name__ = "InetAddressType"
_CgdAnswerAddressType_Object = MibTableColumn
cgdAnswerAddressType = _CgdAnswerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 3),
    _CgdAnswerAddressType_Type()
)
cgdAnswerAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerAddressType.setDescription("This object specifies the type for answer IP address that is returned to DNS client or used for NS query or CRA DNS race.")
_CgdAnswerAddress_Type = InetAddress
_CgdAnswerAddress_Object = MibTableColumn
cgdAnswerAddress = _CgdAnswerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 4),
    _CgdAnswerAddress_Type()
)
cgdAnswerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerAddress.setDescription("This object specifies the answer IP address that is returned to client or used for NS query or CRA DNS race. The type of IP address is identified by cgdAnswerAddressType.")


class _CgdAnswerName_Type(SnmpAdminString):
    """Custom type cgdAnswerName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CgdAnswerName_Type.__name__ = "SnmpAdminString"
_CgdAnswerName_Object = MibTableColumn
cgdAnswerName = _CgdAnswerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 5),
    _CgdAnswerName_Type()
)
cgdAnswerName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerName.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerName.setDescription("This object specifies the name given uniquely for an answer.")


class _CgdAnswerGrpName_Type(SnmpAdminString):
    """Custom type cgdAnswerGrpName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 80),
    )


_CgdAnswerGrpName_Type.__name__ = "SnmpAdminString"
_CgdAnswerGrpName_Object = MibTableColumn
cgdAnswerGrpName = _CgdAnswerGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 6),
    _CgdAnswerGrpName_Type()
)
cgdAnswerGrpName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerGrpName.setDescription("This object specifies the answer group list, to which an answer is associated. Its value must be same as the value configured in cgdAnswerGroupTable.")


class _CgdAnswerAdminState_Type(CiscoGslbAnswerAdminState):
    """Custom type cgdAnswerAdminState based on CiscoGslbAnswerAdminState"""
    defaultValue = 2


_CgdAnswerAdminState_Type.__name__ = "CiscoGslbAnswerAdminState"
_CgdAnswerAdminState_Object = MibTableColumn
cgdAnswerAdminState = _CgdAnswerAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 7),
    _CgdAnswerAdminState_Type()
)
cgdAnswerAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerAdminState.setDescription("This object is used to administratively activate/suspend an answer.")
_CgdAnswerStatus_Type = CiscoGslbAnswerStatus
_CgdAnswerStatus_Object = MibTableColumn
cgdAnswerStatus = _CgdAnswerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 8),
    _CgdAnswerStatus_Type()
)
cgdAnswerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerStatus.setDescription("This object specifies the most recently known status of an answer. If cgdAnswerAdminState is changed to 'suspended' then cgdAnswerStatus should change to 'suspended'. If cgdAnswerAdminState is changed to 'active' then the cgdAnswerStatus should change to 'online'/'offline' depending on whether the answer is avialable or not.")
_CgdAnswerHits_Type = Counter32
_CgdAnswerHits_Object = MibTableColumn
cgdAnswerHits = _CgdAnswerHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 9),
    _CgdAnswerHits_Type()
)
cgdAnswerHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdAnswerHits.setDescription("This object specifies the number of times this answer was used in replying for a DNS query the DNS reply since the GSLB device was last started.")
_CgdAnswerRate1Min_Type = Gauge32
_CgdAnswerRate1Min_Object = MibTableColumn
cgdAnswerRate1Min = _CgdAnswerRate1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 10),
    _CgdAnswerRate1Min_Type()
)
cgdAnswerRate1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerRate1Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerRate1Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdAnswerRate1Min.setDescription("This object specifies the average per second hit count for the answer, calculated during the last one minute.")
_CgdAnswerRate5Min_Type = Gauge32
_CgdAnswerRate5Min_Object = MibTableColumn
cgdAnswerRate5Min = _CgdAnswerRate5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 11),
    _CgdAnswerRate5Min_Type()
)
cgdAnswerRate5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerRate5Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerRate5Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdAnswerRate5Min.setDescription("This object specifies the average per second hit count for the answer, calculated during the last 5 minute interval.")
_CgdAnswerRate30Min_Type = Gauge32
_CgdAnswerRate30Min_Object = MibTableColumn
cgdAnswerRate30Min = _CgdAnswerRate30Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 12),
    _CgdAnswerRate30Min_Type()
)
cgdAnswerRate30Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerRate30Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerRate30Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdAnswerRate30Min.setDescription("This object specifies the average per second hit count for the answer, calculated during the last 30 minute interval.")
_CgdAnswerRate4Hr_Type = Gauge32
_CgdAnswerRate4Hr_Object = MibTableColumn
cgdAnswerRate4Hr = _CgdAnswerRate4Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 13),
    _CgdAnswerRate4Hr_Type()
)
cgdAnswerRate4Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdAnswerRate4Hr.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerRate4Hr.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdAnswerRate4Hr.setDescription("This object specifies the average per second hit count for the answer, calculated during the last 4 hour interval.")


class _CgdAnswerStorageType_Type(StorageType):
    """Custom type cgdAnswerStorageType based on StorageType"""
    defaultValue = 3


_CgdAnswerStorageType_Type.__name__ = "StorageType"
_CgdAnswerStorageType_Object = MibTableColumn
cgdAnswerStorageType = _CgdAnswerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 14),
    _CgdAnswerStorageType_Type()
)
cgdAnswerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdAnswerRowStatus_Type = RowStatus
_CgdAnswerRowStatus_Object = MibTableColumn
cgdAnswerRowStatus = _CgdAnswerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 5, 2, 1, 15),
    _CgdAnswerRowStatus_Type()
)
cgdAnswerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdAnswerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdAnswerRowStatus.setDescription("This object is used to create/delete an entry in the cgdAnswerTable")
_CgdDomain_ObjectIdentity = ObjectIdentity
cgdDomain = _CgdDomain_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6)
)
_CgdDomainListTable_Object = MibTable
cgdDomainListTable = _CgdDomainListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cgdDomainListTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainListTable.setDescription("This table is used to create domain lists. This table consists the domain lists configured and its associated hits.")
_CgdDomainListEntry_Object = MibTableRow
cgdDomainListEntry = _CgdDomainListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 1, 1)
)
cgdDomainListEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdDomainListName"),
)
if mibBuilder.loadTexts:
    cgdDomainListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainListEntry.setDescription("Each entry contains domain list specific statistics and status information. Entries can be added/deleted by administrator action.")


class _CgdDomainListName_Type(SnmpAdminString):
    """Custom type cgdDomainListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgdDomainListName_Type.__name__ = "SnmpAdminString"
_CgdDomainListName_Object = MibTableColumn
cgdDomainListName = _CgdDomainListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 1, 1, 1),
    _CgdDomainListName_Type()
)
cgdDomainListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdDomainListName.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainListName.setDescription("This object specifies the name given uniquely for a domain list.")
_CgdDomainListHits_Type = Counter32
_CgdDomainListHits_Object = MibTableColumn
cgdDomainListHits = _CgdDomainListHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 1, 1, 2),
    _CgdDomainListHits_Type()
)
cgdDomainListHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDomainListHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainListHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdDomainListHits.setDescription("This object specifies the number of times the domains in this domain list was queried since the GSLB device was last started.")


class _CgdDomainListStorageType_Type(StorageType):
    """Custom type cgdDomainListStorageType based on StorageType"""
    defaultValue = 3


_CgdDomainListStorageType_Type.__name__ = "StorageType"
_CgdDomainListStorageType_Object = MibTableColumn
cgdDomainListStorageType = _CgdDomainListStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 1, 1, 3),
    _CgdDomainListStorageType_Type()
)
cgdDomainListStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDomainListStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainListStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdDomainListRowStatus_Type = RowStatus
_CgdDomainListRowStatus_Object = MibTableColumn
cgdDomainListRowStatus = _CgdDomainListRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 1, 1, 4),
    _CgdDomainListRowStatus_Type()
)
cgdDomainListRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDomainListRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainListRowStatus.setDescription("This object is used to create/delete an entry in the cgdDomainListTable.")
_CgdDomainTable_Object = MibTable
cgdDomainTable = _CgdDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cgdDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainTable.setDescription("This table is used to configure domain entries. This table consists the domain names and its association to the domain lists.")
_CgdDomainEntry_Object = MibTableRow
cgdDomainEntry = _CgdDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1)
)
cgdDomainEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdDomainId"),
)
if mibBuilder.loadTexts:
    cgdDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainEntry.setDescription("Each entry contains domain specific statistics and status information. Entries can be added/deleted/modified by administrator action. The following objects are mandatory for the creation of a row: cgdDomainName cgdDomainList")


class _CgdDomainId_Type(Unsigned32):
    """Custom type cgdDomainId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgdDomainId_Type.__name__ = "Unsigned32"
_CgdDomainId_Object = MibTableColumn
cgdDomainId = _CgdDomainId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 1),
    _CgdDomainId_Type()
)
cgdDomainId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdDomainId.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainId.setDescription("This object uniquely identifies a domain.")
_CgdDomainName_Type = InetAddressDNS
_CgdDomainName_Object = MibTableColumn
cgdDomainName = _CgdDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 2),
    _CgdDomainName_Type()
)
cgdDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainName.setDescription("This object specifies, the user assigned DNS name or regular expression for the domain.")


class _CgdDomainList_Type(SnmpAdminString):
    """Custom type cgdDomainList based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgdDomainList_Type.__name__ = "SnmpAdminString"
_CgdDomainList_Object = MibTableColumn
cgdDomainList = _CgdDomainList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 3),
    _CgdDomainList_Type()
)
cgdDomainList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDomainList.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainList.setDescription("This object specifies the domain list to which this domain is associated. Its value must be same as the value configured in cgdDomainListTable.")
_CgdDomainHits_Type = Counter32
_CgdDomainHits_Object = MibTableColumn
cgdDomainHits = _CgdDomainHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 4),
    _CgdDomainHits_Type()
)
cgdDomainHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDomainHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdDomainHits.setDescription("This object specifies the number of times this domain name was queried since the GSLB device was last started.")
_CgdDomainRate1Min_Type = Gauge32
_CgdDomainRate1Min_Object = MibTableColumn
cgdDomainRate1Min = _CgdDomainRate1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 5),
    _CgdDomainRate1Min_Type()
)
cgdDomainRate1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDomainRate1Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainRate1Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdDomainRate1Min.setDescription("This object specifies the average per second hit count for the domain, calculated during the last minute.")
_CgdDomainRate5Min_Type = Gauge32
_CgdDomainRate5Min_Object = MibTableColumn
cgdDomainRate5Min = _CgdDomainRate5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 6),
    _CgdDomainRate5Min_Type()
)
cgdDomainRate5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDomainRate5Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainRate5Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdDomainRate5Min.setDescription("This object specifies the average per second hit count for the domain, calculated during the last 5 minute interval.")
_CgdDomainRate30Min_Type = Gauge32
_CgdDomainRate30Min_Object = MibTableColumn
cgdDomainRate30Min = _CgdDomainRate30Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 7),
    _CgdDomainRate30Min_Type()
)
cgdDomainRate30Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDomainRate30Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainRate30Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdDomainRate30Min.setDescription("This object specifies the average per second hit count for the domain, calculated during the last 30 minute interval.")
_CgdDomainRate4Hr_Type = Gauge32
_CgdDomainRate4Hr_Object = MibTableColumn
cgdDomainRate4Hr = _CgdDomainRate4Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 8),
    _CgdDomainRate4Hr_Type()
)
cgdDomainRate4Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDomainRate4Hr.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainRate4Hr.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdDomainRate4Hr.setDescription("This object specifies the average per second hit count for the domain, calculated during the last 4 hour interval.")


class _CgdDomainStorageType_Type(StorageType):
    """Custom type cgdDomainStorageType based on StorageType"""
    defaultValue = 3


_CgdDomainStorageType_Type.__name__ = "StorageType"
_CgdDomainStorageType_Object = MibTableColumn
cgdDomainStorageType = _CgdDomainStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 9),
    _CgdDomainStorageType_Type()
)
cgdDomainStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDomainStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdDomainRowStatus_Type = RowStatus
_CgdDomainRowStatus_Object = MibTableColumn
cgdDomainRowStatus = _CgdDomainRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 6, 2, 1, 10),
    _CgdDomainRowStatus_Type()
)
cgdDomainRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDomainRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdDomainRowStatus.setDescription("This object is used to create/delete an entry in the cgdDomainTable.")
_CgdSourceAdd_ObjectIdentity = ObjectIdentity
cgdSourceAdd = _CgdSourceAdd_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7)
)
_CgdSourceAddressListTable_Object = MibTable
cgdSourceAddressListTable = _CgdSourceAddressListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cgdSourceAddressListTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressListTable.setDescription("This table is used to configure source address lists. This table consists the source address lists configured and their statistics.")
_CgdSourceAddressListEntry_Object = MibTableRow
cgdSourceAddressListEntry = _CgdSourceAddressListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 1, 1)
)
cgdSourceAddressListEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdSourceAddressListName"),
)
if mibBuilder.loadTexts:
    cgdSourceAddressListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressListEntry.setDescription("Each entry contains source address lists configured and their corresponding statistics. Entries can be added/deleted/modified by administrator action.")


class _CgdSourceAddressListName_Type(SnmpAdminString):
    """Custom type cgdSourceAddressListName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgdSourceAddressListName_Type.__name__ = "SnmpAdminString"
_CgdSourceAddressListName_Object = MibTableColumn
cgdSourceAddressListName = _CgdSourceAddressListName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 1, 1, 1),
    _CgdSourceAddressListName_Type()
)
cgdSourceAddressListName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdSourceAddressListName.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressListName.setDescription("This object specifies the user assigned name for the source address list.")
_CgdSourceAddressListHits_Type = Counter32
_CgdSourceAddressListHits_Object = MibTableColumn
cgdSourceAddressListHits = _CgdSourceAddressListHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 1, 1, 2),
    _CgdSourceAddressListHits_Type()
)
cgdSourceAddressListHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressListHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressListHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdSourceAddressListHits.setDescription("This object specifies the number of times a DNS query originated from the source addresses configured in this source address list since the GSLB device was last started.")


class _CgdSourceAddressListStorageType_Type(StorageType):
    """Custom type cgdSourceAddressListStorageType based on StorageType"""
    defaultValue = 3


_CgdSourceAddressListStorageType_Type.__name__ = "StorageType"
_CgdSourceAddressListStorageType_Object = MibTableColumn
cgdSourceAddressListStorageType = _CgdSourceAddressListStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 1, 1, 3),
    _CgdSourceAddressListStorageType_Type()
)
cgdSourceAddressListStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSourceAddressListStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressListStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdSourceAddressListRowStatus_Type = RowStatus
_CgdSourceAddressListRowStatus_Object = MibTableColumn
cgdSourceAddressListRowStatus = _CgdSourceAddressListRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 1, 1, 4),
    _CgdSourceAddressListRowStatus_Type()
)
cgdSourceAddressListRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSourceAddressListRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressListRowStatus.setDescription("This object is used to create/delete an entry in the cgdSourceAddressListTable.")
_CgdSourceAddressTable_Object = MibTable
cgdSourceAddressTable = _CgdSourceAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cgdSourceAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressTable.setDescription("This table is used to configure source addresses on the GSLB device. It consists of the source addresses configured and its statistics.")
_CgdSourceAddressEntry_Object = MibTableRow
cgdSourceAddressEntry = _CgdSourceAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1)
)
cgdSourceAddressEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdSourceAddressId"),
)
if mibBuilder.loadTexts:
    cgdSourceAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressEntry.setDescription("Each entry contains source address specific statistics and status information. Entries can be added/deleted/modified by administrator action. The following objects are mandatory for a row creation: cgdSourceAddressAddress cgdSourceAddressPrefixLength cgdSourceAddressList")


class _CgdSourceAddressId_Type(Unsigned32):
    """Custom type cgdSourceAddressId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgdSourceAddressId_Type.__name__ = "Unsigned32"
_CgdSourceAddressId_Object = MibTableColumn
cgdSourceAddressId = _CgdSourceAddressId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 1),
    _CgdSourceAddressId_Type()
)
cgdSourceAddressId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdSourceAddressId.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressId.setDescription("This object uniquely identifies a source address instance.")


class _CgdSourceAddressAddressType_Type(InetAddressType):
    """Custom type cgdSourceAddressAddressType based on InetAddressType"""
    defaultValue = 1


_CgdSourceAddressAddressType_Type.__name__ = "InetAddressType"
_CgdSourceAddressAddressType_Object = MibTableColumn
cgdSourceAddressAddressType = _CgdSourceAddressAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 2),
    _CgdSourceAddressAddressType_Type()
)
cgdSourceAddressAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressAddressType.setDescription("This object specifies the source address subnet IP address type to match incoming client requests.")
_CgdSourceAddressAddress_Type = InetAddress
_CgdSourceAddressAddress_Object = MibTableColumn
cgdSourceAddressAddress = _CgdSourceAddressAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 3),
    _CgdSourceAddressAddress_Type()
)
cgdSourceAddressAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressAddress.setDescription("This object specifies the source address subnet IP address to match incoming client requests.")
_CgdSourceAddressPrefixLength_Type = InetAddressPrefixLength
_CgdSourceAddressPrefixLength_Object = MibTableColumn
cgdSourceAddressPrefixLength = _CgdSourceAddressPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 4),
    _CgdSourceAddressPrefixLength_Type()
)
cgdSourceAddressPrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressPrefixLength.setDescription("This object specifies the source address subnet IP mask to match incoming client requests.")


class _CgdSourceAddressList_Type(SnmpAdminString):
    """Custom type cgdSourceAddressList based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgdSourceAddressList_Type.__name__ = "SnmpAdminString"
_CgdSourceAddressList_Object = MibTableColumn
cgdSourceAddressList = _CgdSourceAddressList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 5),
    _CgdSourceAddressList_Type()
)
cgdSourceAddressList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSourceAddressList.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressList.setDescription("This object specifies the source address list to which this source address is associated. Its value must be same as the value configured in cgdSourceAddressListTable.")
_CgdSourceAddressHits_Type = Counter32
_CgdSourceAddressHits_Object = MibTableColumn
cgdSourceAddressHits = _CgdSourceAddressHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 6),
    _CgdSourceAddressHits_Type()
)
cgdSourceAddressHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdSourceAddressHits.setDescription("This object specifies the number of times a DNS query was originated from this source address since the GSLB device was last started.")
_CgdSourceAddressRate1Min_Type = Gauge32
_CgdSourceAddressRate1Min_Object = MibTableColumn
cgdSourceAddressRate1Min = _CgdSourceAddressRate1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 7),
    _CgdSourceAddressRate1Min_Type()
)
cgdSourceAddressRate1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressRate1Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressRate1Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdSourceAddressRate1Min.setDescription("This object specifies the average per second hit count for the source address, calculated during the last minute.")
_CgdSourceAddressRate5Min_Type = Gauge32
_CgdSourceAddressRate5Min_Object = MibTableColumn
cgdSourceAddressRate5Min = _CgdSourceAddressRate5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 8),
    _CgdSourceAddressRate5Min_Type()
)
cgdSourceAddressRate5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressRate5Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressRate5Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdSourceAddressRate5Min.setDescription("This object specifies the average per second hit count for the source address, calculated during the last 5 minute interval.")
_CgdSourceAddressRate30Min_Type = Gauge32
_CgdSourceAddressRate30Min_Object = MibTableColumn
cgdSourceAddressRate30Min = _CgdSourceAddressRate30Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 9),
    _CgdSourceAddressRate30Min_Type()
)
cgdSourceAddressRate30Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressRate30Min.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressRate30Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdSourceAddressRate30Min.setDescription("This object specifies the average per second hit count for the source address, calculated during the last 30 minute interval.")
_CgdSourceAddressRate4Hr_Type = Gauge32
_CgdSourceAddressRate4Hr_Object = MibTableColumn
cgdSourceAddressRate4Hr = _CgdSourceAddressRate4Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 10),
    _CgdSourceAddressRate4Hr_Type()
)
cgdSourceAddressRate4Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdSourceAddressRate4Hr.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressRate4Hr.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgdSourceAddressRate4Hr.setDescription("This object specifies the averaged per second hit count for the source address, calculated during the last 4 hour interval.")


class _CgdSourceAddressStorageType_Type(StorageType):
    """Custom type cgdSourceAddressStorageType based on StorageType"""
    defaultValue = 3


_CgdSourceAddressStorageType_Type.__name__ = "StorageType"
_CgdSourceAddressStorageType_Object = MibTableColumn
cgdSourceAddressStorageType = _CgdSourceAddressStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 11),
    _CgdSourceAddressStorageType_Type()
)
cgdSourceAddressStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSourceAddressStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdSourceAddressRowStatus_Type = RowStatus
_CgdSourceAddressRowStatus_Object = MibTableColumn
cgdSourceAddressRowStatus = _CgdSourceAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 7, 2, 1, 12),
    _CgdSourceAddressRowStatus_Type()
)
cgdSourceAddressRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSourceAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddressRowStatus.setDescription("This object is used to create/delete an entry in the cgdSourceAddressTable.")
_CgdDnsRule_ObjectIdentity = ObjectIdentity
cgdDnsRule = _CgdDnsRule_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8)
)
_CgdClauseTable_Object = MibTable
cgdClauseTable = _CgdClauseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cgdClauseTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseTable.setDescription("This table is used to configure the clauses. This table contains entries for each clause configured and their statistics.")
_CgdClauseEntry_Object = MibTableRow
cgdClauseEntry = _CgdClauseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1)
)
cgdClauseEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdClauseId"),
)
if mibBuilder.loadTexts:
    cgdClauseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseEntry.setDescription("An entry in cgdClauseTable. Each entry contains information on answer group, balance method and also the number of hits on the clause. Entries can be added/deleted by administrator action. The following objects are mandatory for a row creation: cgdClauseAnsGrpName cgdClauseBalanceMethod")


class _CgdClauseId_Type(Unsigned32):
    """Custom type cgdClauseId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgdClauseId_Type.__name__ = "Unsigned32"
_CgdClauseId_Object = MibTableColumn
cgdClauseId = _CgdClauseId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1, 1),
    _CgdClauseId_Type()
)
cgdClauseId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdClauseId.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseId.setDescription("This object uniquely identifies a clause.")
_CgdClauseAnsGrpName_Type = SnmpAdminString
_CgdClauseAnsGrpName_Object = MibTableColumn
cgdClauseAnsGrpName = _CgdClauseAnsGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1, 2),
    _CgdClauseAnsGrpName_Type()
)
cgdClauseAnsGrpName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdClauseAnsGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseAnsGrpName.setDescription("This object specifies the answer group associated with the clause. Its value must be same as the value configured in cgdAnswerGroupTable.")
_CgdClauseBalanceMethod_Type = CiscoGslbBalanceMethod
_CgdClauseBalanceMethod_Object = MibTableColumn
cgdClauseBalanceMethod = _CgdClauseBalanceMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1, 3),
    _CgdClauseBalanceMethod_Type()
)
cgdClauseBalanceMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdClauseBalanceMethod.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseBalanceMethod.setDescription("This object specifies the balance method associated with the clause.")
_CgdClauseHits_Type = Counter32
_CgdClauseHits_Object = MibTableColumn
cgdClauseHits = _CgdClauseHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1, 4),
    _CgdClauseHits_Type()
)
cgdClauseHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdClauseHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdClauseHits.setDescription("This object specifies the number of times this clause was used in repling for a DNS query since the GSLB device was last started.")
_CgdClauseStorageType_Type = StorageType
_CgdClauseStorageType_Object = MibTableColumn
cgdClauseStorageType = _CgdClauseStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1, 5),
    _CgdClauseStorageType_Type()
)
cgdClauseStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdClauseStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdClauseRowStatus_Type = RowStatus
_CgdClauseRowStatus_Object = MibTableColumn
cgdClauseRowStatus = _CgdClauseRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 1, 1, 6),
    _CgdClauseRowStatus_Type()
)
cgdClauseRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdClauseRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdClauseRowStatus.setDescription("This object is used to create/delete an entry in the cgdClauseTable.")
_CgdDnsRuleTable_Object = MibTable
cgdDnsRuleTable = _CgdDnsRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2)
)
if mibBuilder.loadTexts:
    cgdDnsRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleTable.setDescription("This table is used to configure DNS rule. This table consists the DNS rules configured and also the statistics for each rule.")
_CgdDnsRuleEntry_Object = MibTableRow
cgdDnsRuleEntry = _CgdDnsRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1)
)
cgdDnsRuleEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdDnsRuleName"),
)
if mibBuilder.loadTexts:
    cgdDnsRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleEntry.setDescription("An entry in the cgdDnsRuleTable. Each entry contains DNS rule name and clauses associsted with it. Entries can be added/deleted by administrator action.")


class _CgdDnsRuleName_Type(SnmpAdminString):
    """Custom type cgdDnsRuleName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgdDnsRuleName_Type.__name__ = "SnmpAdminString"
_CgdDnsRuleName_Object = MibTableColumn
cgdDnsRuleName = _CgdDnsRuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 1),
    _CgdDnsRuleName_Type()
)
cgdDnsRuleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgdDnsRuleName.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleName.setDescription("This object specifies the user assigned name for the DNS rule.")
_CgdFirstClauseId_Type = Unsigned32
_CgdFirstClauseId_Object = MibTableColumn
cgdFirstClauseId = _CgdFirstClauseId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 2),
    _CgdFirstClauseId_Type()
)
cgdFirstClauseId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdFirstClauseId.setStatus("current")
if mibBuilder.loadTexts:
    cgdFirstClauseId.setDescription("This object is used to associate a clause with the first clause of the DNS rule. The answer will be expected from the clause identified by the value of this object. If not available, value identified in cgdSecondClauseId will be used. Its value must be same as the value configured in cgdClauseTable.")
_CgdSecondClauseId_Type = Unsigned32
_CgdSecondClauseId_Object = MibTableColumn
cgdSecondClauseId = _CgdSecondClauseId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 3),
    _CgdSecondClauseId_Type()
)
cgdSecondClauseId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSecondClauseId.setStatus("current")
if mibBuilder.loadTexts:
    cgdSecondClauseId.setDescription("This object is used to associate a clause with the second clause of the DNS rule. If the answer is not available in the first clause, identified by cgdFirstClauseId, then the second clause is picked, identified by this object. Its value must be same as the value configured in cgdClauseTable.")
_CgdThirdClauseId_Type = Unsigned32
_CgdThirdClauseId_Object = MibTableColumn
cgdThirdClauseId = _CgdThirdClauseId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 4),
    _CgdThirdClauseId_Type()
)
cgdThirdClauseId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdThirdClauseId.setStatus("current")
if mibBuilder.loadTexts:
    cgdThirdClauseId.setDescription("This object is used to associate a clause with the third clause of the DNS rule. If the answer is not available in the first and the second clause, identified by cgdFirstClauseId and cgdThirdClauseId respectively, then the third clause is picked, identified by the object. Its value must be same as the value configured in cgdClauseTable.")
_CgdSourceAddList_Type = SnmpAdminString
_CgdSourceAddList_Object = MibTableColumn
cgdSourceAddList = _CgdSourceAddList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 5),
    _CgdSourceAddList_Type()
)
cgdSourceAddList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdSourceAddList.setStatus("current")
if mibBuilder.loadTexts:
    cgdSourceAddList.setDescription("This object is used to associate a source address list with the DNS rule. Its value must be same as the value configured in cgdSourceAddressListTable. This object is mandatory for a row creation.")
_CgdDNSRuleDomainList_Type = SnmpAdminString
_CgdDNSRuleDomainList_Object = MibTableColumn
cgdDNSRuleDomainList = _CgdDNSRuleDomainList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 6),
    _CgdDNSRuleDomainList_Type()
)
cgdDNSRuleDomainList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDNSRuleDomainList.setStatus("current")
if mibBuilder.loadTexts:
    cgdDNSRuleDomainList.setDescription("This object is used to associate a domain list with the DNS rule. Its value must be same as the value configured in cgdDomainListTable. This object is mandatory for a row creation.")
_CgdDnsRuleHits_Type = Counter32
_CgdDnsRuleHits_Object = MibTableColumn
cgdDnsRuleHits = _CgdDnsRuleHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 7),
    _CgdDnsRuleHits_Type()
)
cgdDnsRuleHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsRuleHits.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleHits.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdDnsRuleHits.setDescription("This object specifies the number of times this DNS rule was used in replying for a DNS query since the GSLB device was last started.")
_CgdDnsRuleSuccesses_Type = Counter32
_CgdDnsRuleSuccesses_Object = MibTableColumn
cgdDnsRuleSuccesses = _CgdDnsRuleSuccesses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 8),
    _CgdDnsRuleSuccesses_Type()
)
cgdDnsRuleSuccesses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgdDnsRuleSuccesses.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleSuccesses.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgdDnsRuleSuccesses.setDescription("This object specifies the number of successes for the DNS rule instance since the GSLB device was last started.")


class _CgdDnsRuleStorageType_Type(StorageType):
    """Custom type cgdDnsRuleStorageType based on StorageType"""
    defaultValue = 3


_CgdDnsRuleStorageType_Type.__name__ = "StorageType"
_CgdDnsRuleStorageType_Object = MibTableColumn
cgdDnsRuleStorageType = _CgdDnsRuleStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 9),
    _CgdDnsRuleStorageType_Type()
)
cgdDnsRuleStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDnsRuleStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgdDnsRuleRowStatus_Type = RowStatus
_CgdDnsRuleRowStatus_Object = MibTableColumn
cgdDnsRuleRowStatus = _CgdDnsRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 1, 8, 2, 1, 10),
    _CgdDnsRuleRowStatus_Type()
)
cgdDnsRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgdDnsRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgdDnsRuleRowStatus.setDescription("This object is used to create/delete an entry in the cgdRuleTable.")
_CiscoGslbDnsMIBConform_ObjectIdentity = ObjectIdentity
ciscoGslbDnsMIBConform = _CiscoGslbDnsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2)
)
_CiscoGslbDnsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGslbDnsMIBCompliances = _CiscoGslbDnsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 1)
)
_CiscoGslbDnsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGslbDnsMIBGroups = _CiscoGslbDnsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2)
)

# Managed Objects groups

ciscoGslbDnsGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 1)
)
ciscoGslbDnsGlobalGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdTotalDomains"),
        ("CISCO-GSLB-DNS-MIB", "cgdTotalDomainLists"),
        ("CISCO-GSLB-DNS-MIB", "cgdTotalSourceAddresses"),
        ("CISCO-GSLB-DNS-MIB", "cgdTotalSourceAddressLists"),
        ("CISCO-GSLB-DNS-MIB", "cgdTotalAnswers"),
        ("CISCO-GSLB-DNS-MIB", "cgdTotalAnswerGroups"),
        ("CISCO-GSLB-DNS-MIB", "cgdTotalRules"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalGroup.setDescription("A collection of objects that provide general configuration information.")

ciscoGslbDnsGlobalStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 2)
)
ciscoGslbDnsGlobalStatsGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdDnsRcvdQueries"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsRcvdHostAddrQueries"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsUnmatchedQueries"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsDroppedQueries"),
        ("CISCO-GSLB-DNS-MIB", "cgdNSFwdSentQueries"),
        ("CISCO-GSLB-DNS-MIB", "cgdNSFwdRcvdResps"),
        ("CISCO-GSLB-DNS-MIB", "cgdBoomServSentReqs"),
        ("CISCO-GSLB-DNS-MIB", "cgdProxLkupSentReqs"),
        ("CISCO-GSLB-DNS-MIB", "cgdProxLkupRcvdResps"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsQueryRateCurrent"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsQueryRatePeak"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsUdpSrcPortErrs"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsTcpSrcPortErrs"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsPollSockErrs"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalStatsGroup.setDescription("A collection of objects that provide general statistics.")

ciscoGslbDnsAnswerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 3)
)
ciscoGslbDnsAnswerGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdAnswerGroupType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerGroupHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerGroupStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerGroupRowStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerAddressType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerAddress"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerName"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerGrpName"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerAdminState"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerRate1Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerRate5Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerRate30Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerRate4Hr"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsAnswerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsAnswerGroup.setDescription("A collection of objects that provide per answer instance status and statistics.")

ciscoGslbDnsDomainGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 4)
)
ciscoGslbDnsDomainGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdDomainListHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainListStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainListRowStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainName"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainList"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainRate1Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainRate5Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainRate30Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainRate4Hr"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdDomainRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsDomainGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsDomainGroup.setDescription("A collection of objects that provide per domain instance status and statistics.")

ciscoGslbDnsSourceAddGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 5)
)
ciscoGslbDnsSourceAddGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdSourceAddressListHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressListStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressListRowStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressAddressType"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressAddress"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressPrefixLength"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressList"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressRate1Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressRate5Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressRate30Min"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressRate4Hr"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddressRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsSourceAddGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsSourceAddGroup.setDescription("A collection of objects that provide per proximity rule instance status and statistics.")

ciscoGslbDnsRuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 6)
)
ciscoGslbDnsRuleGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdFirstClauseId"),
        ("CISCO-GSLB-DNS-MIB", "cgdSecondClauseId"),
        ("CISCO-GSLB-DNS-MIB", "cgdThirdClauseId"),
        ("CISCO-GSLB-DNS-MIB", "cgdSourceAddList"),
        ("CISCO-GSLB-DNS-MIB", "cgdDNSRuleDomainList"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsRuleHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsRuleSuccesses"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsRuleStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsRuleRowStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdClauseAnsGrpName"),
        ("CISCO-GSLB-DNS-MIB", "cgdClauseBalanceMethod"),
        ("CISCO-GSLB-DNS-MIB", "cgdClauseHits"),
        ("CISCO-GSLB-DNS-MIB", "cgdClauseStorageType"),
        ("CISCO-GSLB-DNS-MIB", "cgdClauseRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsRuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsRuleGroup.setDescription("A collection of objects that provide per DNS rule instance status and statistics.")

ciscoGslbDnsNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 7)
)
ciscoGslbDnsNotifControlGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdDnsClauseNotifEnable"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsAnswerNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsNotifControlGroup.setDescription("A collection of objects that control the sending of notifications defined in this MIB module.")

ciscoGslbDnsNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 8)
)
ciscoGslbDnsNotifObjectsGroup.setObjects(
    ("CISCO-GSLB-DNS-MIB", "cgdAnswerPrevStatus")
)
if mibBuilder.loadTexts:
    ciscoGslbDnsNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsNotifObjectsGroup.setDescription("A collection of objects that convey information for notifications defined in this MIB module.")

ciscoGslbDnsGlobalRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 10)
)
ciscoGslbDnsGlobalRateLimitGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdAnsTrapRateLimit"),
        ("CISCO-GSLB-DNS-MIB", "cgdDnsClauseTrapRateLimit"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalRateLimitGroup.setDescription("A collection of objects that provides information on Rate Limit configuration for notifications.")

ciscoGslbDnsGlobalNotifStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 11)
)
ciscoGslbDnsGlobalNotifStatsGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "cgdDroppedAnsNotifs"),
        ("CISCO-GSLB-DNS-MIB", "cgdDroppedDnsClauseNotifs"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalNotifStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbDnsGlobalNotifStatsGroup.setDescription("A collection of objects that provide statistics related to dropped connections.")


# Notification objects

ciscoGslbDnsEventClause = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 0, 1)
)
ciscoGslbDnsEventClause.setObjects(
      *(("SNMPv2-MIB", "sysName"),
        ("CISCO-GSLB-DNS-MIB", "cgdFirstClauseId"),
        ("CISCO-GSLB-DNS-MIB", "cgdSecondClauseId"),
        ("CISCO-GSLB-DNS-MIB", "cgdDroppedDnsClauseNotifs"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsEventClause.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbDnsEventClause.setDescription("This notification is sent when transition occurs from use of one clause to another for selecting an answer on a DNS rule match. For example a transition is said to have occured, when a DNS rule uses a clause identified by cgdSecondClauseId instead of cgdFirstClauseId. -cgdFirstClauseId contains the clause number used for selecting the most recent answer for a DNS rule. -cgdSecondClauseId contains the clause number that was previously used to select an answer for the DNS rule.")

ciscoGslbAnswerEventStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 0, 2)
)
ciscoGslbAnswerEventStatusChange.setObjects(
      *(("SNMPv2-MIB", "sysName"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerName"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerAddressType"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerAddress"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdAnswerPrevStatus"),
        ("CISCO-GSLB-DNS-MIB", "cgdDroppedAnsNotifs"))
)
if mibBuilder.loadTexts:
    ciscoGslbAnswerEventStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbAnswerEventStatusChange.setDescription("This notification is sent when the value of cgdAnswerStatus changes from one state to another.")


# Notifications groups

ciscoGslbDnsNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 2, 9)
)
ciscoGslbDnsNotifGroup.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsEventClause"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbAnswerEventStatusChange"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbDnsNotifGroup.setDescription("A collection of objects used for notifications defined in this MIB module.")


# Agent capabilities


# Module compliance

ciscoGslbDnsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 595, 2, 1, 1)
)
ciscoGslbDnsMIBCompliance.setObjects(
      *(("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsGlobalGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsGlobalStatsGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsAnswerGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsDomainGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsSourceAddGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsRuleGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsNotifControlGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsNotifObjectsGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsNotifGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsGlobalRateLimitGroup"),
        ("CISCO-GSLB-DNS-MIB", "ciscoGslbDnsGlobalNotifStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoGslbDnsMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGslbDnsMIBCompliance.setDescription("Compliance statement for entities which implement the Cisco GSLB DNS MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GSLB-DNS-MIB",
    **{"ciscoGslbDnsMIB": ciscoGslbDnsMIB,
       "ciscoGslbDnsMIBNotifs": ciscoGslbDnsMIBNotifs,
       "ciscoGslbDnsEventClause": ciscoGslbDnsEventClause,
       "ciscoGslbAnswerEventStatusChange": ciscoGslbAnswerEventStatusChange,
       "ciscoGslbDnsMIBObjects": ciscoGslbDnsMIBObjects,
       "cgdNotifControl": cgdNotifControl,
       "cgdDnsClauseNotifEnable": cgdDnsClauseNotifEnable,
       "cgdDnsAnswerNotifEnable": cgdDnsAnswerNotifEnable,
       "cgdNotifObjects": cgdNotifObjects,
       "cgdAnswerPrevStatus": cgdAnswerPrevStatus,
       "cgdGlobal": cgdGlobal,
       "cgdTotalDomains": cgdTotalDomains,
       "cgdTotalDomainLists": cgdTotalDomainLists,
       "cgdTotalSourceAddresses": cgdTotalSourceAddresses,
       "cgdTotalSourceAddressLists": cgdTotalSourceAddressLists,
       "cgdTotalAnswers": cgdTotalAnswers,
       "cgdTotalAnswerGroups": cgdTotalAnswerGroups,
       "cgdTotalRules": cgdTotalRules,
       "cgdAnsTrapRateLimit": cgdAnsTrapRateLimit,
       "cgdDnsClauseTrapRateLimit": cgdDnsClauseTrapRateLimit,
       "cgdGlobalStats": cgdGlobalStats,
       "cgdDnsRcvdQueries": cgdDnsRcvdQueries,
       "cgdDnsRcvdHostAddrQueries": cgdDnsRcvdHostAddrQueries,
       "cgdDnsUnmatchedQueries": cgdDnsUnmatchedQueries,
       "cgdDnsDroppedQueries": cgdDnsDroppedQueries,
       "cgdNSFwdSentQueries": cgdNSFwdSentQueries,
       "cgdNSFwdRcvdResps": cgdNSFwdRcvdResps,
       "cgdBoomServSentReqs": cgdBoomServSentReqs,
       "cgdProxLkupSentReqs": cgdProxLkupSentReqs,
       "cgdProxLkupRcvdResps": cgdProxLkupRcvdResps,
       "cgdDnsQueryRateCurrent": cgdDnsQueryRateCurrent,
       "cgdDnsQueryRatePeak": cgdDnsQueryRatePeak,
       "cgdDnsUdpSrcPortErrs": cgdDnsUdpSrcPortErrs,
       "cgdDnsTcpSrcPortErrs": cgdDnsTcpSrcPortErrs,
       "cgdDnsPollSockErrs": cgdDnsPollSockErrs,
       "cgdDroppedAnsNotifs": cgdDroppedAnsNotifs,
       "cgdDroppedDnsClauseNotifs": cgdDroppedDnsClauseNotifs,
       "cgdAnswer": cgdAnswer,
       "cgdAnswerGroupTable": cgdAnswerGroupTable,
       "cgdAnswerGroupEntry": cgdAnswerGroupEntry,
       "cgdAnswerGroupName": cgdAnswerGroupName,
       "cgdAnswerGroupType": cgdAnswerGroupType,
       "cgdAnswerGroupHits": cgdAnswerGroupHits,
       "cgdAnswerGroupStorageType": cgdAnswerGroupStorageType,
       "cgdAnswerGroupRowStatus": cgdAnswerGroupRowStatus,
       "cgdAnswerTable": cgdAnswerTable,
       "cgdAnswerEntry": cgdAnswerEntry,
       "cgdAnswerId": cgdAnswerId,
       "cgdAnswerType": cgdAnswerType,
       "cgdAnswerAddressType": cgdAnswerAddressType,
       "cgdAnswerAddress": cgdAnswerAddress,
       "cgdAnswerName": cgdAnswerName,
       "cgdAnswerGrpName": cgdAnswerGrpName,
       "cgdAnswerAdminState": cgdAnswerAdminState,
       "cgdAnswerStatus": cgdAnswerStatus,
       "cgdAnswerHits": cgdAnswerHits,
       "cgdAnswerRate1Min": cgdAnswerRate1Min,
       "cgdAnswerRate5Min": cgdAnswerRate5Min,
       "cgdAnswerRate30Min": cgdAnswerRate30Min,
       "cgdAnswerRate4Hr": cgdAnswerRate4Hr,
       "cgdAnswerStorageType": cgdAnswerStorageType,
       "cgdAnswerRowStatus": cgdAnswerRowStatus,
       "cgdDomain": cgdDomain,
       "cgdDomainListTable": cgdDomainListTable,
       "cgdDomainListEntry": cgdDomainListEntry,
       "cgdDomainListName": cgdDomainListName,
       "cgdDomainListHits": cgdDomainListHits,
       "cgdDomainListStorageType": cgdDomainListStorageType,
       "cgdDomainListRowStatus": cgdDomainListRowStatus,
       "cgdDomainTable": cgdDomainTable,
       "cgdDomainEntry": cgdDomainEntry,
       "cgdDomainId": cgdDomainId,
       "cgdDomainName": cgdDomainName,
       "cgdDomainList": cgdDomainList,
       "cgdDomainHits": cgdDomainHits,
       "cgdDomainRate1Min": cgdDomainRate1Min,
       "cgdDomainRate5Min": cgdDomainRate5Min,
       "cgdDomainRate30Min": cgdDomainRate30Min,
       "cgdDomainRate4Hr": cgdDomainRate4Hr,
       "cgdDomainStorageType": cgdDomainStorageType,
       "cgdDomainRowStatus": cgdDomainRowStatus,
       "cgdSourceAdd": cgdSourceAdd,
       "cgdSourceAddressListTable": cgdSourceAddressListTable,
       "cgdSourceAddressListEntry": cgdSourceAddressListEntry,
       "cgdSourceAddressListName": cgdSourceAddressListName,
       "cgdSourceAddressListHits": cgdSourceAddressListHits,
       "cgdSourceAddressListStorageType": cgdSourceAddressListStorageType,
       "cgdSourceAddressListRowStatus": cgdSourceAddressListRowStatus,
       "cgdSourceAddressTable": cgdSourceAddressTable,
       "cgdSourceAddressEntry": cgdSourceAddressEntry,
       "cgdSourceAddressId": cgdSourceAddressId,
       "cgdSourceAddressAddressType": cgdSourceAddressAddressType,
       "cgdSourceAddressAddress": cgdSourceAddressAddress,
       "cgdSourceAddressPrefixLength": cgdSourceAddressPrefixLength,
       "cgdSourceAddressList": cgdSourceAddressList,
       "cgdSourceAddressHits": cgdSourceAddressHits,
       "cgdSourceAddressRate1Min": cgdSourceAddressRate1Min,
       "cgdSourceAddressRate5Min": cgdSourceAddressRate5Min,
       "cgdSourceAddressRate30Min": cgdSourceAddressRate30Min,
       "cgdSourceAddressRate4Hr": cgdSourceAddressRate4Hr,
       "cgdSourceAddressStorageType": cgdSourceAddressStorageType,
       "cgdSourceAddressRowStatus": cgdSourceAddressRowStatus,
       "cgdDnsRule": cgdDnsRule,
       "cgdClauseTable": cgdClauseTable,
       "cgdClauseEntry": cgdClauseEntry,
       "cgdClauseId": cgdClauseId,
       "cgdClauseAnsGrpName": cgdClauseAnsGrpName,
       "cgdClauseBalanceMethod": cgdClauseBalanceMethod,
       "cgdClauseHits": cgdClauseHits,
       "cgdClauseStorageType": cgdClauseStorageType,
       "cgdClauseRowStatus": cgdClauseRowStatus,
       "cgdDnsRuleTable": cgdDnsRuleTable,
       "cgdDnsRuleEntry": cgdDnsRuleEntry,
       "cgdDnsRuleName": cgdDnsRuleName,
       "cgdFirstClauseId": cgdFirstClauseId,
       "cgdSecondClauseId": cgdSecondClauseId,
       "cgdThirdClauseId": cgdThirdClauseId,
       "cgdSourceAddList": cgdSourceAddList,
       "cgdDNSRuleDomainList": cgdDNSRuleDomainList,
       "cgdDnsRuleHits": cgdDnsRuleHits,
       "cgdDnsRuleSuccesses": cgdDnsRuleSuccesses,
       "cgdDnsRuleStorageType": cgdDnsRuleStorageType,
       "cgdDnsRuleRowStatus": cgdDnsRuleRowStatus,
       "ciscoGslbDnsMIBConform": ciscoGslbDnsMIBConform,
       "ciscoGslbDnsMIBCompliances": ciscoGslbDnsMIBCompliances,
       "ciscoGslbDnsMIBCompliance": ciscoGslbDnsMIBCompliance,
       "ciscoGslbDnsMIBGroups": ciscoGslbDnsMIBGroups,
       "ciscoGslbDnsGlobalGroup": ciscoGslbDnsGlobalGroup,
       "ciscoGslbDnsGlobalStatsGroup": ciscoGslbDnsGlobalStatsGroup,
       "ciscoGslbDnsAnswerGroup": ciscoGslbDnsAnswerGroup,
       "ciscoGslbDnsDomainGroup": ciscoGslbDnsDomainGroup,
       "ciscoGslbDnsSourceAddGroup": ciscoGslbDnsSourceAddGroup,
       "ciscoGslbDnsRuleGroup": ciscoGslbDnsRuleGroup,
       "ciscoGslbDnsNotifControlGroup": ciscoGslbDnsNotifControlGroup,
       "ciscoGslbDnsNotifObjectsGroup": ciscoGslbDnsNotifObjectsGroup,
       "ciscoGslbDnsNotifGroup": ciscoGslbDnsNotifGroup,
       "ciscoGslbDnsGlobalRateLimitGroup": ciscoGslbDnsGlobalRateLimitGroup,
       "ciscoGslbDnsGlobalNotifStatsGroup": ciscoGslbDnsGlobalNotifStatsGroup}
)
