# SNMP MIB module (CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:42:00 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoL4L7moduleResourceLimitMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480)
)
if mibBuilder.loadTexts:
    ciscoL4L7moduleResourceLimitMIB.setRevisions(
        ("2013-02-20 00:00",
         "2012-09-20 00:00",
         "2011-06-10 00:00",
         "2011-04-15 00:00",
         "2010-12-06 00:00",
         "2008-03-07 00:00",
         "2008-02-07 00:00",
         "2006-06-19 00:00",
         "2005-08-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoL4L7moduleResourceLimitMIB.setLastUpdated("201302200000Z")
if mibBuilder.loadTexts:
    ciscoL4L7moduleResourceLimitMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoL4L7moduleResourceLimitMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l4l7security@cisco.com")
if mibBuilder.loadTexts:
    ciscoL4L7moduleResourceLimitMIB.setDescription("The MIB module for managing resource classes and configuring limits(max/min) to different resources. The resource referenced in this MIB are in addition to resource information availale in other MIBs. This MIB is applicable to L4-L7 modules which supports managing resource limits using a centralized approach. The resources (but not limited to) configured are of following categories: - TCP/IP Connections - MAC Addresses - syslog buffer, ACL Memmory - NAT Translations etc ciscoL4L7ResourceClassTable is used for adding/deleting resource classes. Resource class is identified by a name to which limits of multiple resources can be configured. ciscoL4L7ResourceLimitTable is used for adding/deleting limits to resources in a resource class. This limit is either maximum value and/or minimal value. ciscoL4L7ResourceRateLimitTable is used for adding/deleting rate limits to resources in a resource class. Terminologies used: ARP - Address Resolution Protocol. ACL - Access Control List. NAT - Network Address Translation. NBAR - Network Based Application Recognition. BPDU - Bridge Protocol Data Unit.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoResourceClass(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used for representing resource classes. A resource class is identified by a name preferably in human readable form. This resource class is used for identifying different type of resources. The resource class can represent single resource type or multiple resource type. Resource category examples: memory, connections NAT(network address translation) translations, number of syslog messages etc."


class CiscoResourceLimitType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("macAddresses", 2),
          ("concurrentConns", 3),
          ("mgmtConnections", 4),
          ("proxyConns", 5),
          ("probes", 6),
          ("stickyEntries", 7),
          ("natTranslations", 8),
          ("regexState", 9),
          ("aclMemory", 10),
          ("syslogBuffer", 11),
          ("ipReassemBuffer", 12),
          ("tcpOOOBuffer", 13),
          ("sslConnections", 14),
          ("hosts", 15),
          ("ipsecSessions", 16),
          ("asdmSessions", 17),
          ("sshSessions", 18),
          ("telnetSessions", 19),
          ("cpu", 20),
          ("memory", 21))
    )

    if mibBuilder.loadTexts:
        description = "This object represents the resource type. The possible values are : all (1) : This is not a resource. However this value acts as the wild card value to set all the resources at the same time. If an entry exists with this value, then for all the resources that are not configured in this table will have the value specified in this entry. macAddresses(2) : The number of MAC addresses allowed in the MAC address table. concurrentConns (3) : Concurrent TCP/UDP connections that are supported. Connections exist between any two hosts. This is applicable for through the box connections only. mgmtConnections (4) : This is applicable for to-the-box traffic only. proxyConns (5) : Sticky connections limit traffic to the individual real servers by allowing multiple connections from the same client to stick (or attach) to the same real server using source IP addresses, source IP subnets, cookies, and the secure socket layer (SSL) or by redirecting these connections using Hypertext Transfer Protocol (HTTP) redirect messages. probes (6) : the number of health probes. stickyEntries (7) : the number of sticky entries. This refers to statically configured entries and dynamically created ones. It represents the pool of entries available for use/re-use. natTranslations (8) : the number of NAT Translations. regexState (9) : Regular expression state. Regex states are nodes in the regular expression state graph, used for matching and sticking on HTTP fields such as URL, header, cookies. aclMemory (10) : Memory that is allocated for managing ACLs. ipReassemBuffer (11) : buffer that is allocated for IP Reassembly. syslogBuffer (12) : buffer that is allocated for syslog messages that can be logged in the system. tcpOOOBuffer (13) : buffer that is allocated for TCP Out Of Order packets. sslConnections (14) : The number of SSL Connections. hosts (15) : Number of hosts allowed through the system. ipsecSessions (16) : Number of IPSec management sessions. asdmSessions (17) : Number of ASDM management sessions. sshSessions (18) : Number of SSH management sessions. telnetSessions (19) : Number of Telnet management sessions. cpu (20) : CPU utilization by the system. memory (21) : Memory utilization by the system."


class CiscoRateLimitResourceType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("arpRequestsXmt", 2),
          ("arpResponses", 3),
          ("bandwidth", 4),
          ("connections", 5),
          ("appInspections", 6),
          ("syslog", 7),
          ("sslBandwidth", 8),
          ("sslConnections", 9),
          ("mgmtBandwidth", 10),
          ("throughput", 11),
          ("missedMac", 12),
          ("httpCompression", 13))
    )

    if mibBuilder.loadTexts:
        description = "This object represents the resource type for which rate limiting needs to be done. The value for rate limiting is specified in crlRateLimitResourceMin and crlRateLimitResourceMax. The possible value(s) are : all (1) : This value represents a wildcard value to mean all the resources. arpRequestsXmt (2) : ARP requests generated per second arpResponses (3) : ARP responses to received ARP requests per second. bandwidth (4) : Bandwidth of the card in bytes per second. connections (5) : connections per second. appInspections (6) : application inspections per second. syslog (7) : syslog messages per second. sslBandwidth (8) : SSL bandwidth in bytes per second. sslConnections (9) : SSL connections per second. mgmtBandwidth (10): Management (to-the-ACE) traffic in bytes per second. throughput (11): User (through-the-ACE) traffic in bytes per second. missedMac (12): Number of ARP resolution requests in packets per second. httpCompression (13): Compression rate for HTTP traffic in bytes per second."


class CiscoResourceType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30)
        )
    )
    namedValues = NamedValues(
        *(("lMacAddresses", 1),
          ("lConcurrentConns", 2),
          ("lMgmtConnections", 3),
          ("lProxyConns", 4),
          ("lProbes", 5),
          ("lStickyEntries", 6),
          ("lNatTranslations", 7),
          ("lRegexState", 8),
          ("lAclMemory", 9),
          ("lIpReassemBuffer", 10),
          ("lSyslogBuffer", 11),
          ("lTcpOOOBuffer", 12),
          ("lSslConnections", 13),
          ("lHosts", 14),
          ("lIpsecSessions", 15),
          ("lAsdmSessions", 16),
          ("lSshSessions", 17),
          ("lTelnetSessions", 18),
          ("rlArpRequestsXmt", 19),
          ("rlArpResponses", 20),
          ("rlBandwidth", 21),
          ("rlConnections", 22),
          ("rlAppInspections", 23),
          ("rlSyslog", 24),
          ("rlSslBandwidth", 25),
          ("rlSslConnections", 26),
          ("rlMgmtBandwidth", 27),
          ("rlThroughput", 28),
          ("rlMissedMac", 29),
          ("rlHttpCompression", 30))
    )

    if mibBuilder.loadTexts:
        description = "This object represents a resource type. The possible values for this object are: lMacAddresses (1) : Refer to 'macAddresses' in CiscoResourceLimitType. lConcurrentConns (2) : Refer to 'concurrentConns' in CiscoResourceLimitType. lMgmtConnections (3) : Refer to 'mgmtConnections' in CiscoResourceLimitType. lProxyConns (4) : Refer to 'proxyConns' in CiscoResourceLimitType. lProbes (5) : Refer to 'probes' in CiscoResourceLimitType. lStickyEntries (6) : Refer to 'stickyEntries' in CiscoResourceLimitType. lNatTranslations (7) : Refer to 'natTranslations' in CiscoResourceLimitType. lRegexState (8) : Refer to 'regexState' in CiscoResourceLimitType. lAclMemory (9) : Refer to 'aclMemory' in CiscoResourceLimitType. lIpReassemBuffer (10) : Refer to 'ipReassemBuffer' in CiscoResourceLimitType. lSyslogBuffer (11) : Refer to 'syslogBuffer' in CiscoResourceLimitType. lTcpOOOBuffer (12) : Refer to 'tcpOOOBuffer' in CiscoResourceLimitType. lSslConnections (13) : Refer to 'sslConnections' in CiscoResourceLimitType. lHosts (14) : Refer to 'hosts' in CiscoResourceLimitType. lIpsecSessions (15) : Refer to 'ipsecSessions' in CiscoResourceLimitType. lAsdmSessions (16) : Refer to 'asdmSessions' in CiscoResourceLimitType. lSshSessions (17) : Refer to 'sshSessions' in CiscoResourceLimitType. lTelnetSessions (18) : Refer to 'telnetSessions' in CiscoResourceLimitType. rlArpRequestsXmt (19) : Refer to 'arpRequestsXmt' in CiscoRateLimitResourceType. rlArpResponses (20) : Refer to 'arpResponses' in CiscoRateLimitResourceType. rlBandwidth (21) : Refer to 'bandwidth' in CiscoRateLimitResourceType. rlConnections (22) : Refer to 'connections' in CiscoRateLimitResourceType. rlAppInspections (23) : Refer to 'appInspections' in CiscoRateLimitResourceType. rlSyslog (24) : Refer to 'syslog' in CiscoRateLimitResourceType. rlSslBandwidth (25) : Refer to 'sslBandwidth' in CiscoRateLimitResourceType. rlSslConnections (26) : Refer to 'sslConnections' in CiscoRateLimitResourceType. rlMgmtBandwidth (27) : Refer to 'mgmtBandwidth' in CiscoRateLimitResourceType. rlThroughput (28) : Refer to 'throughput' in CiscoRateLimitResourceType. rlMissedMac (29) : Refer to 'missedMac' in CiscoRateLimitResourceType. rlHttpCompression (30) : Refer to 'httpCompression' in CiscoRateLimitResourceType."


class CiscoBufferUtilPercentage(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-2"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )

    if mibBuilder.loadTexts:
        description = "Buffer utilization as a percentage and should be presented in using xx.yy format."


# MIB Managed Objects in the order of their OIDs

_CiscoL4L7ResourceLimitNotifs_ObjectIdentity = ObjectIdentity
ciscoL4L7ResourceLimitNotifs = _CiscoL4L7ResourceLimitNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0)
)
_CiscoL4L7ResourceLimitMIBObjects_ObjectIdentity = ObjectIdentity
ciscoL4L7ResourceLimitMIBObjects = _CiscoL4L7ResourceLimitMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1)
)
_CrlResource_ObjectIdentity = ObjectIdentity
crlResource = _CrlResource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1)
)
_CiscoL4L7ResourceClassTable_Object = MibTable
ciscoL4L7ResourceClassTable = _CiscoL4L7ResourceClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceClassTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceClassTable.setDescription("This table contains one row per resource class. This table is used for adding/deleting the resource class in the system. A resource class can contain limits for different category of resources and these resources can be configured using other tables.")
_CiscoL4L7ResourceClassEntry_Object = MibTableRow
ciscoL4L7ResourceClassEntry = _CiscoL4L7ResourceClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 1, 1)
)
ciscoL4L7ResourceClassEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceClassName"),
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceClassEntry.setDescription("Information about a particular resource class. Each entry provides the name of class. The entPhysicalIndex refers to resource manageable component in entPhysicalTable with entPhysicalClass -> 'module'.")
_CrlResourceClassName_Type = CiscoResourceClass
_CrlResourceClassName_Object = MibTableColumn
crlResourceClassName = _CrlResourceClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 1, 1, 1),
    _CrlResourceClassName_Type()
)
crlResourceClassName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crlResourceClassName.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceClassName.setDescription("This object identifies a unique resource class in a resource manageable component identified by entPhysicalIndex.")


class _CrlResourceClassStorageType_Type(StorageType):
    """Custom type crlResourceClassStorageType based on StorageType"""
    defaultValue = 3


_CrlResourceClassStorageType_Type.__name__ = "StorageType"
_CrlResourceClassStorageType_Object = MibTableColumn
crlResourceClassStorageType = _CrlResourceClassStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 1, 1, 2),
    _CrlResourceClassStorageType_Type()
)
crlResourceClassStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceClassStorageType.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceClassStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. This object can not be modified when the value of crlResourceClassRowStatus is 'active'.")
_CrlResourceClassRowStatus_Type = RowStatus
_CrlResourceClassRowStatus_Object = MibTableColumn
crlResourceClassRowStatus = _CrlResourceClassRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 1, 1, 3),
    _CrlResourceClassRowStatus_Type()
)
crlResourceClassRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceClassRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceClassRowStatus.setDescription("This object is used for adding/deleting resource classes in a system.")
_CiscoL4L7ResourceLimitTable_Object = MibTable
ciscoL4L7ResourceLimitTable = _CiscoL4L7ResourceLimitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitTable.setDescription("This table is used for adding resource limits to resources in a resource class.")
_CiscoL4L7ResourceLimitEntry_Object = MibTableRow
ciscoL4L7ResourceLimitEntry = _CiscoL4L7ResourceLimitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1)
)
ciscoL4L7ResourceLimitEntry.setIndexNames(
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceClassName"),
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitType"),
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitEntry.setDescription("Information about a particular resource in a resource class. Each entry provides the type of resource, the limit that is supported for that resource and type of the limit value.")
_CrlResourceLimitType_Type = CiscoResourceLimitType
_CrlResourceLimitType_Object = MibTableColumn
crlResourceLimitType = _CrlResourceLimitType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 2),
    _CrlResourceLimitType_Type()
)
crlResourceLimitType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crlResourceLimitType.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitType.setDescription("This object represents the type of resource in a resource class identified by crlResourceClassName.")


class _CrlResourceLimitValueType_Type(Integer32):
    """Custom type crlResourceLimitValueType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("absolute", 1),
          ("percentage", 2))
    )


_CrlResourceLimitValueType_Type.__name__ = "Integer32"
_CrlResourceLimitValueType_Object = MibTableColumn
crlResourceLimitValueType = _CrlResourceLimitValueType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 3),
    _CrlResourceLimitValueType_Type()
)
crlResourceLimitValueType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceLimitValueType.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitValueType.setDescription("This object represents the type of value specified in crlResourceLimitMax and crlResourceLimitMin objects. The possible values are : absolute (1) : the value represents an absolute number. percentage (2) : the value represents the % of the total available for the system. In this case only crlResourceLimitMax object is applicable.")


class _CrlResourceLimitMin_Type(Unsigned32):
    """Custom type crlResourceLimitMin based on Unsigned32"""
    defaultValue = 0


_CrlResourceLimitMin_Type.__name__ = "Unsigned32"
_CrlResourceLimitMin_Object = MibTableColumn
crlResourceLimitMin = _CrlResourceLimitMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 4),
    _CrlResourceLimitMin_Type()
)
crlResourceLimitMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceLimitMin.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitMin.setDescription("This object represents the rate limit allowed for the resource identified by 'ciscoResourceLimitType'. This value cannot be greater than the value specified in ciscoResourceLimitMax. The value zero signifies that this object is not applicable to the resource.")


class _CrlResourceLimitMax_Type(Unsigned32):
    """Custom type crlResourceLimitMax based on Unsigned32"""
    defaultValue = 0


_CrlResourceLimitMax_Type.__name__ = "Unsigned32"
_CrlResourceLimitMax_Object = MibTableColumn
crlResourceLimitMax = _CrlResourceLimitMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 5),
    _CrlResourceLimitMax_Type()
)
crlResourceLimitMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceLimitMax.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitMax.setDescription("This object represents the limit allowed for the resource identified by 'ciscoResourceLimitType'. The value zero specifies that this resource can be used until the system limit reached.")


class _CrlResourceLimitStorageType_Type(StorageType):
    """Custom type crlResourceLimitStorageType based on StorageType"""
    defaultValue = 3


_CrlResourceLimitStorageType_Type.__name__ = "StorageType"
_CrlResourceLimitStorageType_Object = MibTableColumn
crlResourceLimitStorageType = _CrlResourceLimitStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 6),
    _CrlResourceLimitStorageType_Type()
)
crlResourceLimitStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceLimitStorageType.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. This object cannot be modified when the value of crlResourceLimitRowStatus is 'active'.")
_CrlResourceLimitRowStatus_Type = RowStatus
_CrlResourceLimitRowStatus_Object = MibTableColumn
crlResourceLimitRowStatus = _CrlResourceLimitRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 7),
    _CrlResourceLimitRowStatus_Type()
)
crlResourceLimitRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceLimitRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitRowStatus.setDescription("This object is used for adding/deleting entries in this table.")
_CrlResourceLimitCurrentUsage_Type = Gauge32
_CrlResourceLimitCurrentUsage_Object = MibTableColumn
crlResourceLimitCurrentUsage = _CrlResourceLimitCurrentUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 8),
    _CrlResourceLimitCurrentUsage_Type()
)
crlResourceLimitCurrentUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceLimitCurrentUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitCurrentUsage.setDescription("This object indicates the number of resources identified by 'ciscoResourceLimitType', that are currently being used in the system.")
_CrlResourceLimitPeakUsage_Type = Gauge32
_CrlResourceLimitPeakUsage_Object = MibTableColumn
crlResourceLimitPeakUsage = _CrlResourceLimitPeakUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 9),
    _CrlResourceLimitPeakUsage_Type()
)
crlResourceLimitPeakUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceLimitPeakUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitPeakUsage.setDescription("This object represents the peak usage of the resource identified by 'ciscoResourceLimitType' since the statistics were last cleared either through the command line interface or bacause of the system reboot.")
_CrlResourceLimitReqsDeniedCount_Type = Counter32
_CrlResourceLimitReqsDeniedCount_Object = MibTableColumn
crlResourceLimitReqsDeniedCount = _CrlResourceLimitReqsDeniedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 2, 1, 10),
    _CrlResourceLimitReqsDeniedCount_Type()
)
crlResourceLimitReqsDeniedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceLimitReqsDeniedCount.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceLimitReqsDeniedCount.setDescription("This object represents the number of resource requests that were denied when the configured resource limit is exceeded for the resource identified by 'ciscoResourceLimitType'. The value for resource limiting is specified in 'crlResourceLimitMax'.")
_CiscoL4L7ResourceRateLimitTable_Object = MibTable
ciscoL4L7ResourceRateLimitTable = _CiscoL4L7ResourceRateLimitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitTable.setDescription("This table is used for adding/deleting the rate limiting of the resources in a resource class.")
_CiscoL4L7ResourceRateLimitEntry_Object = MibTableRow
ciscoL4L7ResourceRateLimitEntry = _CiscoL4L7ResourceRateLimitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1)
)
ciscoL4L7ResourceRateLimitEntry.setIndexNames(
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceClassName"),
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceType"),
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitEntry.setDescription("Information about an entry in the table Each entry provides the name of group, the rate configured for a resource.")
_CrlRateLimitResourceType_Type = CiscoRateLimitResourceType
_CrlRateLimitResourceType_Object = MibTableColumn
crlRateLimitResourceType = _CrlRateLimitResourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 1),
    _CrlRateLimitResourceType_Type()
)
crlRateLimitResourceType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crlRateLimitResourceType.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceType.setDescription("This object represents the resource type for which rate limiting needs to be done. The value for rate limiting is specified in crlRateLimitResourceMin and crlRateLimitResourceMax.")


class _CrlRateLimitResourceMin_Type(Unsigned32):
    """Custom type crlRateLimitResourceMin based on Unsigned32"""
    defaultValue = 0


_CrlRateLimitResourceMin_Type.__name__ = "Unsigned32"
_CrlRateLimitResourceMin_Object = MibTableColumn
crlRateLimitResourceMin = _CrlRateLimitResourceMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 2),
    _CrlRateLimitResourceMin_Type()
)
crlRateLimitResourceMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlRateLimitResourceMin.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceMin.setDescription("This object represents the rate limit allowed for the resource identified by 'crlRateLimitResourceType'. This value cannot be greater than the value specified in crlRateLimitResourceMax. The value zero signifies that this object is not applicable to the resource.")


class _CrlRateLimitResourceMax_Type(Unsigned32):
    """Custom type crlRateLimitResourceMax based on Unsigned32"""
    defaultValue = 0


_CrlRateLimitResourceMax_Type.__name__ = "Unsigned32"
_CrlRateLimitResourceMax_Object = MibTableColumn
crlRateLimitResourceMax = _CrlRateLimitResourceMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 3),
    _CrlRateLimitResourceMax_Type()
)
crlRateLimitResourceMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlRateLimitResourceMax.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceMax.setDescription("This object represents the limit allowed for the resource identified by 'crlRateLimitResourceType'. The value zero specifies that this resource can be used until the system limit reached.")


class _CrlRateLimitResourceStorageType_Type(StorageType):
    """Custom type crlRateLimitResourceStorageType based on StorageType"""
    defaultValue = 3


_CrlRateLimitResourceStorageType_Type.__name__ = "StorageType"
_CrlRateLimitResourceStorageType_Object = MibTableColumn
crlRateLimitResourceStorageType = _CrlRateLimitResourceStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 4),
    _CrlRateLimitResourceStorageType_Type()
)
crlRateLimitResourceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlRateLimitResourceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. This object cannot be modified when the value of crlRateLimitResourceRowStatus is 'active'.")
_CrlRateLimitResourceRowStatus_Type = RowStatus
_CrlRateLimitResourceRowStatus_Object = MibTableColumn
crlRateLimitResourceRowStatus = _CrlRateLimitResourceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 5),
    _CrlRateLimitResourceRowStatus_Type()
)
crlRateLimitResourceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlRateLimitResourceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object cannot be set to 'active' until all the mandatory objects have valid value.")
_CrlRateLimitResourceCurrentUsage_Type = Gauge32
_CrlRateLimitResourceCurrentUsage_Object = MibTableColumn
crlRateLimitResourceCurrentUsage = _CrlRateLimitResourceCurrentUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 6),
    _CrlRateLimitResourceCurrentUsage_Type()
)
crlRateLimitResourceCurrentUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlRateLimitResourceCurrentUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceCurrentUsage.setDescription("This object indicates the number of resources identified by 'crlRateLimitResourceType', that are currently being used in the system.")
_CrlRateLimitResourcePeakUsage_Type = Gauge32
_CrlRateLimitResourcePeakUsage_Object = MibTableColumn
crlRateLimitResourcePeakUsage = _CrlRateLimitResourcePeakUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 7),
    _CrlRateLimitResourcePeakUsage_Type()
)
crlRateLimitResourcePeakUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlRateLimitResourcePeakUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourcePeakUsage.setDescription("This object represents the peak usage of the resource identified by 'crlRateLimitResourceType' since the statistics were last cleared either through the command line interface or bacause of the system reboot.")
_CrlRateLimitResourceReqsDeniedCount_Type = Counter32
_CrlRateLimitResourceReqsDeniedCount_Object = MibTableColumn
crlRateLimitResourceReqsDeniedCount = _CrlRateLimitResourceReqsDeniedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 4, 1, 8),
    _CrlRateLimitResourceReqsDeniedCount_Type()
)
crlRateLimitResourceReqsDeniedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlRateLimitResourceReqsDeniedCount.setStatus("current")
if mibBuilder.loadTexts:
    crlRateLimitResourceReqsDeniedCount.setDescription("This object represents the number of resource requests that were denied when the configured rate limit is exceeded for the resource identified by 'crlRateLimitResourceType'. The value for rate limiting is specified in 'crlRateLimitResourceMax'.")
_CiscoL4L7ResourceUsageSummaryTable_Object = MibTable
ciscoL4L7ResourceUsageSummaryTable = _CiscoL4L7ResourceUsageSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceUsageSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceUsageSummaryTable.setDescription("This table provides the statistics for each resource type in a system. The resource usage statistics can be: - current usage for the resource. - peak usage for the resource. - Number of times the resource request were denied when the configured limit or rate-limit is exceeded for the resource.")
_CiscoL4L7ResourceUsageSummaryEntry_Object = MibTableRow
ciscoL4L7ResourceUsageSummaryEntry = _CiscoL4L7ResourceUsageSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1)
)
ciscoL4L7ResourceUsageSummaryEntry.setIndexNames(
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryType"),
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceUsageSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceUsageSummaryEntry.setDescription("An entry in ciscoL4L7ResourceUsageSummaryTable. Each entry provides the resource usage parameters in a system. An entry is created when an entry is created in either 'ciscoL4L7ResourceLimitTable' or 'ciscoL4L7ResourceRateLimitTable'. An entry is deleted when an entry is deleted from either 'ciscoL4L7ResourceLimitTable' or 'ciscoL4L7ResourceRateLimitTable'.")
_CrlResourceSummaryType_Type = CiscoResourceType
_CrlResourceSummaryType_Object = MibTableColumn
crlResourceSummaryType = _CrlResourceSummaryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 1),
    _CrlResourceSummaryType_Type()
)
crlResourceSummaryType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crlResourceSummaryType.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryType.setDescription("This object represents a type of resource in the system.")
_CrlResourceSummaryCurrentUsage_Type = Gauge32
_CrlResourceSummaryCurrentUsage_Object = MibTableColumn
crlResourceSummaryCurrentUsage = _CrlResourceSummaryCurrentUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 2),
    _CrlResourceSummaryCurrentUsage_Type()
)
crlResourceSummaryCurrentUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceSummaryCurrentUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryCurrentUsage.setDescription("This object indicates the current usage of the resource in the system.")
_CrlResourceSummaryPeakUsage_Type = Gauge32
_CrlResourceSummaryPeakUsage_Object = MibTableColumn
crlResourceSummaryPeakUsage = _CrlResourceSummaryPeakUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 3),
    _CrlResourceSummaryPeakUsage_Type()
)
crlResourceSummaryPeakUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceSummaryPeakUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryPeakUsage.setDescription("This object represents the peak usage of the resource in the system.")
_CrlResourceSummaryReqsDeniedCount_Type = Counter64
_CrlResourceSummaryReqsDeniedCount_Object = MibTableColumn
crlResourceSummaryReqsDeniedCount = _CrlResourceSummaryReqsDeniedCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 4),
    _CrlResourceSummaryReqsDeniedCount_Type()
)
crlResourceSummaryReqsDeniedCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceSummaryReqsDeniedCount.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryReqsDeniedCount.setDescription("This object represents the number of resource requests that were denied in the system when the configured limit is exceeded for the resource. The value for limiting is specified in 'crlResourceLimitMax' and the value for rate limiting is specified in 'crlRateLimitResourceMax'.")
_CrlResourceSummaryLastClearedTime_Type = TimeStamp
_CrlResourceSummaryLastClearedTime_Object = MibTableColumn
crlResourceSummaryLastClearedTime = _CrlResourceSummaryLastClearedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 5),
    _CrlResourceSummaryLastClearedTime_Type()
)
crlResourceSummaryLastClearedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlResourceSummaryLastClearedTime.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryLastClearedTime.setDescription("This object represents the time when the value of the object identified by 'crlResourceSummaryPeakUsage' is last cleared or reset. A value of 0 (zero) signifies that the value has not been cleared since the last system reboot.")


class _CrlResourceSummaryStorageType_Type(StorageType):
    """Custom type crlResourceSummaryStorageType based on StorageType"""
    defaultValue = 3


_CrlResourceSummaryStorageType_Type.__name__ = "StorageType"
_CrlResourceSummaryStorageType_Object = MibTableColumn
crlResourceSummaryStorageType = _CrlResourceSummaryStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 6),
    _CrlResourceSummaryStorageType_Type()
)
crlResourceSummaryStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceSummaryStorageType.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. This object cannot be modified when the value of 'crlResourceSummaryRowStatus' is 'active'.")
_CrlResourceSummaryRowStatus_Type = RowStatus
_CrlResourceSummaryRowStatus_Object = MibTableColumn
crlResourceSummaryRowStatus = _CrlResourceSummaryRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 5, 1, 7),
    _CrlResourceSummaryRowStatus_Type()
)
crlResourceSummaryRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crlResourceSummaryRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    crlResourceSummaryRowStatus.setDescription("This object is used for adding/deleting entries in this table. This object cannot be set to 'active' until all the mandatory objects have valid value.")
_CiscoL4L7BufferUtilizationTable_Object = MibTable
ciscoL4L7BufferUtilizationTable = _CiscoL4L7BufferUtilizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationTable.setDescription("This table provides the statistics for buffer utilization in a system. The buffer utilization statistics can be: - absolute buffer usage value per network processor(NP). - percentage buffer usage per network processor(NP).")
_CiscoL4L7BufferUtilizationEntry_Object = MibTableRow
ciscoL4L7BufferUtilizationEntry = _CiscoL4L7BufferUtilizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1)
)
ciscoL4L7BufferUtilizationEntry.setIndexNames(
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrNetworkProcessor"),
)
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationEntry.setDescription("An entry in ciscoL4L7BufferUtilizationTable. Each entry provides the buffer usage in a system.")
_ClrNetworkProcessor_Type = Unsigned32
_ClrNetworkProcessor_Object = MibTableColumn
clrNetworkProcessor = _ClrNetworkProcessor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 1),
    _ClrNetworkProcessor_Type()
)
clrNetworkProcessor.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clrNetworkProcessor.setStatus("current")
if mibBuilder.loadTexts:
    clrNetworkProcessor.setDescription("This object represents network processor number(NP) in the system.")
_CrlBufferUsageValue_Type = Gauge32
_CrlBufferUsageValue_Object = MibTableColumn
crlBufferUsageValue = _CrlBufferUsageValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 2),
    _CrlBufferUsageValue_Type()
)
crlBufferUsageValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlBufferUsageValue.setStatus("current")
if mibBuilder.loadTexts:
    crlBufferUsageValue.setUnits("buffers")
if mibBuilder.loadTexts:
    crlBufferUsageValue.setDescription("This object indicates the absolute buffer usage in the system.")
_CrlPercentageBufferUsage_Type = CiscoBufferUtilPercentage
_CrlPercentageBufferUsage_Object = MibTableColumn
crlPercentageBufferUsage = _CrlPercentageBufferUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 3),
    _CrlPercentageBufferUsage_Type()
)
crlPercentageBufferUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlPercentageBufferUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlPercentageBufferUsage.setUnits("percentage")
if mibBuilder.loadTexts:
    crlPercentageBufferUsage.setDescription("This object represents the percentage buffer usage in the the decimal format to allow historical information to be collected.")
_CrlPercentageBufferUsageDisplay_Type = SnmpAdminString
_CrlPercentageBufferUsageDisplay_Object = MibTableColumn
crlPercentageBufferUsageDisplay = _CrlPercentageBufferUsageDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 4),
    _CrlPercentageBufferUsageDisplay_Type()
)
crlPercentageBufferUsageDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlPercentageBufferUsageDisplay.setStatus("current")
if mibBuilder.loadTexts:
    crlPercentageBufferUsageDisplay.setUnits("percentage")
if mibBuilder.loadTexts:
    crlPercentageBufferUsageDisplay.setDescription("This object represents the percentage buffer usage in the string format to all interactive access to simple display format.")
_CrlExternalBufferUsageValue_Type = Gauge32
_CrlExternalBufferUsageValue_Object = MibTableColumn
crlExternalBufferUsageValue = _CrlExternalBufferUsageValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 5),
    _CrlExternalBufferUsageValue_Type()
)
crlExternalBufferUsageValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlExternalBufferUsageValue.setStatus("current")
if mibBuilder.loadTexts:
    crlExternalBufferUsageValue.setUnits("buffers")
if mibBuilder.loadTexts:
    crlExternalBufferUsageValue.setDescription("This object indicates the absolute external buffer usage in the system.")
_CrlExternalPercentageBufferUsage_Type = CiscoBufferUtilPercentage
_CrlExternalPercentageBufferUsage_Object = MibTableColumn
crlExternalPercentageBufferUsage = _CrlExternalPercentageBufferUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 6),
    _CrlExternalPercentageBufferUsage_Type()
)
crlExternalPercentageBufferUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlExternalPercentageBufferUsage.setStatus("current")
if mibBuilder.loadTexts:
    crlExternalPercentageBufferUsage.setUnits("percentage")
if mibBuilder.loadTexts:
    crlExternalPercentageBufferUsage.setDescription("This object represents the percentage external buffer usage in the the decimal format to allow historical information to be collected.")
_CrlExternalPercentageBufferUsageDisplay_Type = SnmpAdminString
_CrlExternalPercentageBufferUsageDisplay_Object = MibTableColumn
crlExternalPercentageBufferUsageDisplay = _CrlExternalPercentageBufferUsageDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 6, 1, 7),
    _CrlExternalPercentageBufferUsageDisplay_Type()
)
crlExternalPercentageBufferUsageDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crlExternalPercentageBufferUsageDisplay.setStatus("current")
if mibBuilder.loadTexts:
    crlExternalPercentageBufferUsageDisplay.setUnits("percentage")
if mibBuilder.loadTexts:
    crlExternalPercentageBufferUsageDisplay.setDescription("This object represents the percentage external buffer usage in the string format to all interactive access to simple display format.")
_CiscoL4L7NpCpuUtilTable_Object = MibTable
ciscoL4L7NpCpuUtilTable = _CiscoL4L7NpCpuUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 7)
)
if mibBuilder.loadTexts:
    ciscoL4L7NpCpuUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7NpCpuUtilTable.setDescription("This table lists the CPU utilization statistics for each NP (network processor) in the device.")
_CiscoL4L7NpCpuUtilEntry_Object = MibTableRow
ciscoL4L7NpCpuUtilEntry = _CiscoL4L7NpCpuUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 7, 1)
)
ciscoL4L7NpCpuUtilEntry.setIndexNames(
    (0, "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrNetworkProcessor"),
)
if mibBuilder.loadTexts:
    ciscoL4L7NpCpuUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7NpCpuUtilEntry.setDescription("Each row contains the average CPU utilization of all sub-processors for a network processor identified by its clrNetworkProcessor value.")
_ClrNpCpuUtilizationAverage_Type = Gauge32
_ClrNpCpuUtilizationAverage_Object = MibTableColumn
clrNpCpuUtilizationAverage = _ClrNpCpuUtilizationAverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 1, 7, 1, 1),
    _ClrNpCpuUtilizationAverage_Type()
)
clrNpCpuUtilizationAverage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrNpCpuUtilizationAverage.setStatus("current")
if mibBuilder.loadTexts:
    clrNpCpuUtilizationAverage.setDescription("This object indicates the average CPU utilization of all sub-processors belonged to a particular network processor at that instance.")
_CrlNotificationObjects_ObjectIdentity = ObjectIdentity
crlNotificationObjects = _CrlNotificationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 2)
)


class _ClrResourceLimitReachedNotifEnabled_Type(TruthValue):
    """Custom type clrResourceLimitReachedNotifEnabled based on TruthValue"""
    defaultValue = 2


_ClrResourceLimitReachedNotifEnabled_Type.__name__ = "TruthValue"
_ClrResourceLimitReachedNotifEnabled_Object = MibScalar
clrResourceLimitReachedNotifEnabled = _ClrResourceLimitReachedNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 2, 1),
    _ClrResourceLimitReachedNotifEnabled_Type()
)
clrResourceLimitReachedNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clrResourceLimitReachedNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clrResourceLimitReachedNotifEnabled.setDescription("This object controls the generation of 'clrResourceLimitReachedNotifRev1' notification. 'true' Indicates that clrResourceLimitReachedNotifRev1 notification is to be generated when the configured resource limit is reached. 'false' Indicates that clrResourceLimitReachedNotifRev1 notification generation is disabled.")


class _ClrResourceRateLimitReachedNotifEnabled_Type(TruthValue):
    """Custom type clrResourceRateLimitReachedNotifEnabled based on TruthValue"""
    defaultValue = 2


_ClrResourceRateLimitReachedNotifEnabled_Type.__name__ = "TruthValue"
_ClrResourceRateLimitReachedNotifEnabled_Object = MibScalar
clrResourceRateLimitReachedNotifEnabled = _ClrResourceRateLimitReachedNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 2, 2),
    _ClrResourceRateLimitReachedNotifEnabled_Type()
)
clrResourceRateLimitReachedNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clrResourceRateLimitReachedNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clrResourceRateLimitReachedNotifEnabled.setDescription("This object controls the generation of 'clrResourceRateLimitReachedNotifRev1' notification. 'true' Indicates that clrResourceRateLimitReachedNotifRev1 notification is to be generated when the configured resource rate limit is reached. 'false' Indicates that clrResourceRateLimitReachedNotifRev1 notification generation is disabled.")
_CrlNotificationOnlyObjects_ObjectIdentity = ObjectIdentity
crlNotificationOnlyObjects = _CrlNotificationOnlyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3)
)


class _CrlNotifType_Type(Integer32):
    """Custom type crlNotifType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("risingHighThresh", 1),
          ("fallingMinThresh", 2),
          ("fallingWatermarkThresh", 3),
          ("risingWatermarkThresh", 4))
    )


_CrlNotifType_Type.__name__ = "Integer32"
_CrlNotifType_Object = MibScalar
crlNotifType = _CrlNotifType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 1),
    _CrlNotifType_Type()
)
crlNotifType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifType.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifType.setDescription("This object indicates type of notification.")


class _CrlNotifContextOrSystem_Type(Integer32):
    """Custom type crlNotifContextOrSystem based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("system", 1),
          ("context", 2))
    )


_CrlNotifContextOrSystem_Type.__name__ = "Integer32"
_CrlNotifContextOrSystem_Object = MibScalar
crlNotifContextOrSystem = _CrlNotifContextOrSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 2),
    _CrlNotifContextOrSystem_Type()
)
crlNotifContextOrSystem.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifContextOrSystem.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifContextOrSystem.setDescription("This object indicates the notification sent is at the system level or at the context level.")
_CrlNotifContextName_Type = SnmpAdminString
_CrlNotifContextName_Object = MibScalar
crlNotifContextName = _CrlNotifContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 3),
    _CrlNotifContextName_Type()
)
crlNotifContextName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifContextName.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifContextName.setDescription("This object indicates the context name associated with notifications.")
_CrlNotifCurrentUsagePcnt_Type = Unsigned32
_CrlNotifCurrentUsagePcnt_Object = MibScalar
crlNotifCurrentUsagePcnt = _CrlNotifCurrentUsagePcnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 4),
    _CrlNotifCurrentUsagePcnt_Type()
)
crlNotifCurrentUsagePcnt.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifCurrentUsagePcnt.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifCurrentUsagePcnt.setUnits("percent")
if mibBuilder.loadTexts:
    crlNotifCurrentUsagePcnt.setDescription("This object indicates the current usage percent of the resource associated with notifications.")


class _CrlNotifMaxThresholdPcnt_Type(Unsigned32):
    """Custom type crlNotifMaxThresholdPcnt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrlNotifMaxThresholdPcnt_Type.__name__ = "Unsigned32"
_CrlNotifMaxThresholdPcnt_Object = MibScalar
crlNotifMaxThresholdPcnt = _CrlNotifMaxThresholdPcnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 5),
    _CrlNotifMaxThresholdPcnt_Type()
)
crlNotifMaxThresholdPcnt.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifMaxThresholdPcnt.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifMaxThresholdPcnt.setUnits("percent")
if mibBuilder.loadTexts:
    crlNotifMaxThresholdPcnt.setDescription("This object indicates the maximum threshold percent of the resource/rate associated with notifications. This object is used to raise the risingHighThresh notification when the current usage identified by crlNotifCurrentUsagePcnt exceeds maximum threshold identified by crlNotifMaxThresholdPcnt.")


class _CrlNotifWatermarkPcnt_Type(Unsigned32):
    """Custom type crlNotifWatermarkPcnt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrlNotifWatermarkPcnt_Type.__name__ = "Unsigned32"
_CrlNotifWatermarkPcnt_Object = MibScalar
crlNotifWatermarkPcnt = _CrlNotifWatermarkPcnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 6),
    _CrlNotifWatermarkPcnt_Type()
)
crlNotifWatermarkPcnt.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifWatermarkPcnt.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifWatermarkPcnt.setUnits("percent")
if mibBuilder.loadTexts:
    crlNotifWatermarkPcnt.setDescription("This object indicates the watermark threshold percent of the resource/rate associated with notifications. This object is used to raise the risingWatermarkThresh/fallingWatermarkThresh notifications when the current usage identified by crlNotifCurrentUsagePcnt exceeds high or falls below watermark threshold identified by crlNotifWatermarkPcnt.")


class _CrlNotifMinThresholdPcnt_Type(Unsigned32):
    """Custom type crlNotifMinThresholdPcnt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrlNotifMinThresholdPcnt_Type.__name__ = "Unsigned32"
_CrlNotifMinThresholdPcnt_Object = MibScalar
crlNotifMinThresholdPcnt = _CrlNotifMinThresholdPcnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 7),
    _CrlNotifMinThresholdPcnt_Type()
)
crlNotifMinThresholdPcnt.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifMinThresholdPcnt.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifMinThresholdPcnt.setUnits("percent")
if mibBuilder.loadTexts:
    crlNotifMinThresholdPcnt.setDescription("This object indicates the minimum threshold percent of the resource/rate associated with notifications. This object is used to raise the fallingWatermarkThresh notification when the current usage identified by crlNotifCurrentUsagePcnt falls below minimum threshold identified by crlNotifMinThresholdPcnt.")


class _CrlNotifSourceType_Type(Integer32):
    """Custom type crlNotifSourceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("virtualIP", 1),
          ("realServer", 2))
    )


_CrlNotifSourceType_Type.__name__ = "Integer32"
_CrlNotifSourceType_Object = MibScalar
crlNotifSourceType = _CrlNotifSourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 8),
    _CrlNotifSourceType_Type()
)
crlNotifSourceType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifSourceType.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifSourceType.setDescription("This object indicates the notification sent is at the real server level or at virtual ip level. Rserver is a real server e.g. a linux machine which services the client requests. Virtual IP is a IP address which is advertised to the outside world from the Data Center for communication with the server.")
_CrlNotifRealServerName_Type = SnmpAdminString
_CrlNotifRealServerName_Object = MibScalar
crlNotifRealServerName = _CrlNotifRealServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 9),
    _CrlNotifRealServerName_Type()
)
crlNotifRealServerName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifRealServerName.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifRealServerName.setDescription("This object indicates the real server name associated with notifications.")
_CrlNotifVirtualIPAddrType_Type = InetAddressType
_CrlNotifVirtualIPAddrType_Object = MibScalar
crlNotifVirtualIPAddrType = _CrlNotifVirtualIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 10),
    _CrlNotifVirtualIPAddrType_Type()
)
crlNotifVirtualIPAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifVirtualIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifVirtualIPAddrType.setDescription("This object indicates type of the Virtual IP address i.e. IPv4 or IPv6.")
_CrlNotifVirtualIPAddress_Type = InetAddress
_CrlNotifVirtualIPAddress_Object = MibScalar
crlNotifVirtualIPAddress = _CrlNotifVirtualIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 1, 3, 11),
    _CrlNotifVirtualIPAddress_Type()
)
crlNotifVirtualIPAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    crlNotifVirtualIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    crlNotifVirtualIPAddress.setDescription("This object indicates the Virtual IP (VIP) Adress associated with notifications.")
_CiscoResourceLimitMIBConform_ObjectIdentity = ObjectIdentity
ciscoResourceLimitMIBConform = _CiscoResourceLimitMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 2)
)
_CiscoL4L7ResourceLimitConformance_ObjectIdentity = ObjectIdentity
ciscoL4L7ResourceLimitConformance = _CiscoL4L7ResourceLimitConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3)
)
_CiscoL4L7ResourceLimitCompliances_ObjectIdentity = ObjectIdentity
ciscoL4L7ResourceLimitCompliances = _CiscoL4L7ResourceLimitCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1)
)
_CiscoL4L7ResourceLimitGroups_ObjectIdentity = ObjectIdentity
ciscoL4L7ResourceLimitGroups = _CiscoL4L7ResourceLimitGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2)
)

# Managed Objects groups

ciscoL4L7ResourceClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 1)
)
ciscoL4L7ResourceClassGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceClassStorageType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceClassRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceClassGroup.setDescription("The collection of objects which are used to represent resource class in a system.")

ciscoL4L7ResourceLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 2)
)
ciscoL4L7ResourceLimitGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitValueType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMin"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMax"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitStorageType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitGroup.setDescription("The collection of objects which are used to represent limits of resources in a resource class.")

ciscoL4L7ResourceRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 3)
)
ciscoL4L7ResourceRateLimitGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMin"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMax"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceStorageType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitGroup.setDescription("The collection of objects which are used to represent rate limits for resources.")

ciscoL4L7ResourceLimitUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 4)
)
ciscoL4L7ResourceLimitUsageGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitPeakUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitReqsDeniedCount"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitUsageGroup.setDescription("The collection of objects which are used to represent limit usage for resources.")

ciscoL4L7ResourceRateLimitUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 5)
)
ciscoL4L7ResourceRateLimitUsageGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourcePeakUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceReqsDeniedCount"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceRateLimitUsageGroup.setDescription("The collection of objects which are used to represent rate limit usage for resources.")

ciscoL4L7ResourceNotifEnabledGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 6)
)
ciscoL4L7ResourceNotifEnabledGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceLimitReachedNotifEnabled"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceRateLimitReachedNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifEnabledGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifEnabledGroup.setDescription("The collection of objects which are used to represent limit usage for resources.")

ciscoL4L7ResourceUsageSummaryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 8)
)
ciscoL4L7ResourceUsageSummaryGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryPeakUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryReqsDeniedCount"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryLastClearedTime"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryStorageType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceSummaryRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceUsageSummaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceUsageSummaryGroup.setDescription("The collection of objects which are used to represent usage summary for resources across the system.")

ciscoL4L7BufferUtilizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 9)
)
ciscoL4L7BufferUtilizationGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlBufferUsageValue"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlPercentageBufferUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlPercentageBufferUsageDisplay"))
)
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationGroup.setDescription("The collection of objects which are used to represent buffer utilization across the system. ciscoL4L7BufferUtilizationGroup object is superseded by ciscoL4L7BufferUtilizationGroupRev1.")

ciscoL4L7NpCpuUtilizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 10)
)
ciscoL4L7NpCpuUtilizationGroup.setObjects(
    ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrNpCpuUtilizationAverage")
)
if mibBuilder.loadTexts:
    ciscoL4L7NpCpuUtilizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7NpCpuUtilizationGroup.setDescription("A collection of objects providing CPU utilization of network processors.")

ciscoL4L7BufferUtilizationGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 11)
)
ciscoL4L7BufferUtilizationGroupRev1.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlBufferUsageValue"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlPercentageBufferUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlPercentageBufferUsageDisplay"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlExternalBufferUsageValue"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlExternalPercentageBufferUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlExternalPercentageBufferUsageDisplay"))
)
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7BufferUtilizationGroupRev1.setDescription("The collection of objects which are used to represent buffer utilization across the system.")

ciscoL4L7ResourceNotifOnlyObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 13)
)
ciscoL4L7ResourceNotifOnlyObjectsGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifCurrentUsagePcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMaxThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifWatermarkPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMinThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextOrSystem"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextName"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifOnlyObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifOnlyObjectsGroup.setDescription("A collection of object(s) providing variable binding information for resource notifications.")

ciscoL4L7ResourceNotifOnlyObjectsGroupExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 15)
)
ciscoL4L7ResourceNotifOnlyObjectsGroupExt.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifSourceType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifRealServerName"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifVirtualIPAddrType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifVirtualIPAddress"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifOnlyObjectsGroupExt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifOnlyObjectsGroupExt.setDescription("A collection of object(s) providing variable binding information for resource notifications.")


# Notification objects

clrResourceLimitReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0, 1)
)
clrResourceLimitReached.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitValueType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMax"))
)
if mibBuilder.loadTexts:
    clrResourceLimitReached.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clrResourceLimitReached.setDescription("This notification is generated when the configured resource limit value specified in 'crlResourceLimitMax' is reached for a particular resource. This resource is identified by 'crlResourceLimitType' in ciscoL4L7ResourceLimitTable. clrResourceLimitReached object is superseded by clrResourceLimitReachedNotif.")

clrResourceRateLimitReached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0, 2)
)
clrResourceRateLimitReached.setObjects(
    ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMax")
)
if mibBuilder.loadTexts:
    clrResourceRateLimitReached.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clrResourceRateLimitReached.setDescription("This notification is generated when the configured rate limit value specified in 'crlRateLimitResourceMax' is reached for a particular resource. This resource is identified by 'crlRateLimitResourceType' in ciscoL4L7ResourceRateLimitTable. clrResourceRateLimitReached object is superseded by clrResourceRateLimitReachedNotif.")

clrResourceLimitReachedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0, 3)
)
clrResourceLimitReachedNotif.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMax"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMin"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifCurrentUsagePcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMaxThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifWatermarkPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMinThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextOrSystem"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextName"))
)
if mibBuilder.loadTexts:
    clrResourceLimitReachedNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clrResourceLimitReachedNotif.setDescription("The notification will be generated when the current resource usage identified by crlResourceLimitCurrentUsage exceeds/falls below the user configured thresholds identified by crlNotifMaxThresholdPcnt, crlNotifMinThresholdPcnt and crlNotifWatermarkPcnt. Notifications will be generated on the following conditions 1. crlResourceLimitCurrentUsage exceeds crlNotifMaxThresholdPcnt 2. crlResourceLimitCurrentUsage falls below high crlNotifWatermarkPcnt 3. crlResourceLimitCurrentUsage falls below crlNotifMinThresholdPcnt 4. crlResourceLimitCurrentUsage exceeds low crlNotifWatermarkPcnt. clrResourceLimitReachedNotif object is superseded by clrResourceLimitReachedNotifRev1.")

clrResourceRateLimitReachedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0, 4)
)
clrResourceRateLimitReachedNotif.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMax"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMin"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifCurrentUsagePcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMaxThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifWatermarkPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMinThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextOrSystem"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextName"))
)
if mibBuilder.loadTexts:
    clrResourceRateLimitReachedNotif.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    clrResourceRateLimitReachedNotif.setDescription("The notification will be generated when the current resource rate usage identified by crlResourceRateLimitCurrentUsage exceeds/falls below the user configured thresholds identified by crlNotifMaxThresholdPcnt, crlNotifMinThresholdPcnt and crlNotifWatermarkPcnt. Notifications will be generated on the following conditions 1. crlResourceRateLimitCurrentUsage exceeds crlNotifMaxThresholdPcnt 2. crlResourceRateLimitCurrentUsage falls below high crlNotifWatermarkPcnt 3. crlResourceRateLimitCurrentUsage falls below crlNotifMinThresholdPcnt 4. crlResourceRateLimitCurrentUsage exceeds low crlNotifWatermarkPcnt clrResourceRateLimitReachedNotif object is superseded by clrResourceRateLimitReachedNotifRev1.")

clrResourceRateLimitReachedNotifRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0, 5)
)
clrResourceRateLimitReachedNotifRev1.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMax"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlRateLimitResourceMin"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifCurrentUsagePcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMaxThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifWatermarkPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMinThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextOrSystem"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextName"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifSourceType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifRealServerName"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifVirtualIPAddrType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifVirtualIPAddress"))
)
if mibBuilder.loadTexts:
    clrResourceRateLimitReachedNotifRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clrResourceRateLimitReachedNotifRev1.setDescription("The notification will be generated when the current resource usage rate identified by crlResourceRateLimitCurrentUsage exceeds/falls below the user configured thresholds identified by crlNotifMaxThresholdPcnt, crlNotifMinThresholdPcnt and crlNotifWatermarkPcnt. Notifications will be generated on the following conditions 1. crlResourceRateLimitCurrentUsage exceeds crlNotifMaxThresholdPcnt 2. crlResourceRateLimitCurrentUsage falls below high crlNotifWatermarkPcnt 3. crlResourceRateLimitCurrentUsage falls below crlNotifMinThresholdPcnt 4. crlResourceRateLimitCurrentUsage exceeds low crlNotifWatermarkPcnt")

clrResourceLimitReachedNotifRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 0, 6)
)
clrResourceLimitReachedNotifRev1.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitCurrentUsage"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMax"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlResourceLimitMin"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifCurrentUsagePcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMaxThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifWatermarkPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifMinThresholdPcnt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextOrSystem"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifContextName"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifSourceType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifRealServerName"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifVirtualIPAddrType"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "crlNotifVirtualIPAddress"))
)
if mibBuilder.loadTexts:
    clrResourceLimitReachedNotifRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clrResourceLimitReachedNotifRev1.setDescription("The notification will be generated when the current resource usage identified by crlResourceLimitCurrentUsage exceeds/falls below the user configured thresholds identified by crlNotifMaxThresholdPcnt, crlNotifMinThresholdPcnt and crlNotifWatermarkPcnt. Notifications will be generated on the following conditions 1. crlResourceLimitCurrentUsage exceeds crlNotifMaxThresholdPcnt 2. crlResourceLimitCurrentUsage falls below high crlNotifWatermarkPcnt 3. crlResourceLimitCurrentUsage falls below crlNotifMinThresholdPcnt 4. crlResourceLimitCurrentUsage exceeds low crlNotifWatermarkPcnt.")


# Notifications groups

ciscoL4L7ResourceNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 7)
)
ciscoL4L7ResourceNotifGroup.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceLimitReached"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceRateLimitReached"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifGroup.setDescription("The collection of objects which are used to represent rate limit usage for resources. ciscoL4L7ResourceNotifGroup object is superseded by ciscoL4L7ResourceNotifGroupRev1.")

ciscoL4L7ResourceNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 12)
)
ciscoL4L7ResourceNotifGroupRev1.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceLimitReachedNotif"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceRateLimitReachedNotif"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifGroupRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifGroupRev1.setDescription("The collection of notifications which are used to report resources usages to raising/falling below the configured thresholds. ciscoL4L7ResourceNotifGroupRev1 object is superseded by ciscoL4L7ResourceNotifGroupRev2.")

ciscoL4L7ResourceNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 2, 14)
)
ciscoL4L7ResourceNotifGroupRev2.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceLimitReachedNotifRev1"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "clrResourceRateLimitReachedNotifRev1"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifGroupRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceNotifGroupRev2.setDescription("The collection of notifications which are used to report resources usages to raising/falling below the configured thresholds.")


# Agent capabilities


# Module compliance

ciscoL4L7ResourceLimitCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 1)
)
ciscoL4L7ResourceLimitCompliance.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitCompliance.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 2)
)
ciscoL4L7ResourceLimitComplianceRev1.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev1.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 3)
)
ciscoL4L7ResourceLimitComplianceRev2.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceUsageSummaryGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev2.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 4)
)
ciscoL4L7ResourceLimitComplianceRev3.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7BufferUtilizationGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceUsageSummaryGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev3.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 5)
)
ciscoL4L7ResourceLimitComplianceRev4.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7BufferUtilizationGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7NpCpuUtilizationGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceUsageSummaryGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev4.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 6)
)
ciscoL4L7ResourceLimitComplianceRev5.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7BufferUtilizationGroupRev1"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7NpCpuUtilizationGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceUsageSummaryGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev5.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 7)
)
ciscoL4L7ResourceLimitComplianceRev6.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7BufferUtilizationGroupRev1"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7NpCpuUtilizationGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceUsageSummaryGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifOnlyObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev6.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")

ciscoL4L7ResourceLimitComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 480, 3, 1, 8)
)
ciscoL4L7ResourceLimitComplianceRev7.setObjects(
      *(("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceClassGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7BufferUtilizationGroupRev1"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7NpCpuUtilizationGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceRateLimitUsageGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifEnabledGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceUsageSummaryGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifOnlyObjectsGroup"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifOnlyObjectsGroupExt"),
        ("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB", "ciscoL4L7ResourceNotifGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoL4L7ResourceLimitComplianceRev7.setDescription("The compliance statement for SNMP entities which implement CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB",
    **{"CiscoResourceClass": CiscoResourceClass,
       "CiscoResourceLimitType": CiscoResourceLimitType,
       "CiscoRateLimitResourceType": CiscoRateLimitResourceType,
       "CiscoResourceType": CiscoResourceType,
       "CiscoBufferUtilPercentage": CiscoBufferUtilPercentage,
       "ciscoL4L7moduleResourceLimitMIB": ciscoL4L7moduleResourceLimitMIB,
       "ciscoL4L7ResourceLimitNotifs": ciscoL4L7ResourceLimitNotifs,
       "clrResourceLimitReached": clrResourceLimitReached,
       "clrResourceRateLimitReached": clrResourceRateLimitReached,
       "clrResourceLimitReachedNotif": clrResourceLimitReachedNotif,
       "clrResourceRateLimitReachedNotif": clrResourceRateLimitReachedNotif,
       "clrResourceRateLimitReachedNotifRev1": clrResourceRateLimitReachedNotifRev1,
       "clrResourceLimitReachedNotifRev1": clrResourceLimitReachedNotifRev1,
       "ciscoL4L7ResourceLimitMIBObjects": ciscoL4L7ResourceLimitMIBObjects,
       "crlResource": crlResource,
       "ciscoL4L7ResourceClassTable": ciscoL4L7ResourceClassTable,
       "ciscoL4L7ResourceClassEntry": ciscoL4L7ResourceClassEntry,
       "crlResourceClassName": crlResourceClassName,
       "crlResourceClassStorageType": crlResourceClassStorageType,
       "crlResourceClassRowStatus": crlResourceClassRowStatus,
       "ciscoL4L7ResourceLimitTable": ciscoL4L7ResourceLimitTable,
       "ciscoL4L7ResourceLimitEntry": ciscoL4L7ResourceLimitEntry,
       "crlResourceLimitType": crlResourceLimitType,
       "crlResourceLimitValueType": crlResourceLimitValueType,
       "crlResourceLimitMin": crlResourceLimitMin,
       "crlResourceLimitMax": crlResourceLimitMax,
       "crlResourceLimitStorageType": crlResourceLimitStorageType,
       "crlResourceLimitRowStatus": crlResourceLimitRowStatus,
       "crlResourceLimitCurrentUsage": crlResourceLimitCurrentUsage,
       "crlResourceLimitPeakUsage": crlResourceLimitPeakUsage,
       "crlResourceLimitReqsDeniedCount": crlResourceLimitReqsDeniedCount,
       "ciscoL4L7ResourceRateLimitTable": ciscoL4L7ResourceRateLimitTable,
       "ciscoL4L7ResourceRateLimitEntry": ciscoL4L7ResourceRateLimitEntry,
       "crlRateLimitResourceType": crlRateLimitResourceType,
       "crlRateLimitResourceMin": crlRateLimitResourceMin,
       "crlRateLimitResourceMax": crlRateLimitResourceMax,
       "crlRateLimitResourceStorageType": crlRateLimitResourceStorageType,
       "crlRateLimitResourceRowStatus": crlRateLimitResourceRowStatus,
       "crlRateLimitResourceCurrentUsage": crlRateLimitResourceCurrentUsage,
       "crlRateLimitResourcePeakUsage": crlRateLimitResourcePeakUsage,
       "crlRateLimitResourceReqsDeniedCount": crlRateLimitResourceReqsDeniedCount,
       "ciscoL4L7ResourceUsageSummaryTable": ciscoL4L7ResourceUsageSummaryTable,
       "ciscoL4L7ResourceUsageSummaryEntry": ciscoL4L7ResourceUsageSummaryEntry,
       "crlResourceSummaryType": crlResourceSummaryType,
       "crlResourceSummaryCurrentUsage": crlResourceSummaryCurrentUsage,
       "crlResourceSummaryPeakUsage": crlResourceSummaryPeakUsage,
       "crlResourceSummaryReqsDeniedCount": crlResourceSummaryReqsDeniedCount,
       "crlResourceSummaryLastClearedTime": crlResourceSummaryLastClearedTime,
       "crlResourceSummaryStorageType": crlResourceSummaryStorageType,
       "crlResourceSummaryRowStatus": crlResourceSummaryRowStatus,
       "ciscoL4L7BufferUtilizationTable": ciscoL4L7BufferUtilizationTable,
       "ciscoL4L7BufferUtilizationEntry": ciscoL4L7BufferUtilizationEntry,
       "clrNetworkProcessor": clrNetworkProcessor,
       "crlBufferUsageValue": crlBufferUsageValue,
       "crlPercentageBufferUsage": crlPercentageBufferUsage,
       "crlPercentageBufferUsageDisplay": crlPercentageBufferUsageDisplay,
       "crlExternalBufferUsageValue": crlExternalBufferUsageValue,
       "crlExternalPercentageBufferUsage": crlExternalPercentageBufferUsage,
       "crlExternalPercentageBufferUsageDisplay": crlExternalPercentageBufferUsageDisplay,
       "ciscoL4L7NpCpuUtilTable": ciscoL4L7NpCpuUtilTable,
       "ciscoL4L7NpCpuUtilEntry": ciscoL4L7NpCpuUtilEntry,
       "clrNpCpuUtilizationAverage": clrNpCpuUtilizationAverage,
       "crlNotificationObjects": crlNotificationObjects,
       "clrResourceLimitReachedNotifEnabled": clrResourceLimitReachedNotifEnabled,
       "clrResourceRateLimitReachedNotifEnabled": clrResourceRateLimitReachedNotifEnabled,
       "crlNotificationOnlyObjects": crlNotificationOnlyObjects,
       "crlNotifType": crlNotifType,
       "crlNotifContextOrSystem": crlNotifContextOrSystem,
       "crlNotifContextName": crlNotifContextName,
       "crlNotifCurrentUsagePcnt": crlNotifCurrentUsagePcnt,
       "crlNotifMaxThresholdPcnt": crlNotifMaxThresholdPcnt,
       "crlNotifWatermarkPcnt": crlNotifWatermarkPcnt,
       "crlNotifMinThresholdPcnt": crlNotifMinThresholdPcnt,
       "crlNotifSourceType": crlNotifSourceType,
       "crlNotifRealServerName": crlNotifRealServerName,
       "crlNotifVirtualIPAddrType": crlNotifVirtualIPAddrType,
       "crlNotifVirtualIPAddress": crlNotifVirtualIPAddress,
       "ciscoResourceLimitMIBConform": ciscoResourceLimitMIBConform,
       "ciscoL4L7ResourceLimitConformance": ciscoL4L7ResourceLimitConformance,
       "ciscoL4L7ResourceLimitCompliances": ciscoL4L7ResourceLimitCompliances,
       "ciscoL4L7ResourceLimitCompliance": ciscoL4L7ResourceLimitCompliance,
       "ciscoL4L7ResourceLimitComplianceRev1": ciscoL4L7ResourceLimitComplianceRev1,
       "ciscoL4L7ResourceLimitComplianceRev2": ciscoL4L7ResourceLimitComplianceRev2,
       "ciscoL4L7ResourceLimitComplianceRev3": ciscoL4L7ResourceLimitComplianceRev3,
       "ciscoL4L7ResourceLimitComplianceRev4": ciscoL4L7ResourceLimitComplianceRev4,
       "ciscoL4L7ResourceLimitComplianceRev5": ciscoL4L7ResourceLimitComplianceRev5,
       "ciscoL4L7ResourceLimitComplianceRev6": ciscoL4L7ResourceLimitComplianceRev6,
       "ciscoL4L7ResourceLimitComplianceRev7": ciscoL4L7ResourceLimitComplianceRev7,
       "ciscoL4L7ResourceLimitGroups": ciscoL4L7ResourceLimitGroups,
       "ciscoL4L7ResourceClassGroup": ciscoL4L7ResourceClassGroup,
       "ciscoL4L7ResourceLimitGroup": ciscoL4L7ResourceLimitGroup,
       "ciscoL4L7ResourceRateLimitGroup": ciscoL4L7ResourceRateLimitGroup,
       "ciscoL4L7ResourceLimitUsageGroup": ciscoL4L7ResourceLimitUsageGroup,
       "ciscoL4L7ResourceRateLimitUsageGroup": ciscoL4L7ResourceRateLimitUsageGroup,
       "ciscoL4L7ResourceNotifEnabledGroup": ciscoL4L7ResourceNotifEnabledGroup,
       "ciscoL4L7ResourceNotifGroup": ciscoL4L7ResourceNotifGroup,
       "ciscoL4L7ResourceUsageSummaryGroup": ciscoL4L7ResourceUsageSummaryGroup,
       "ciscoL4L7BufferUtilizationGroup": ciscoL4L7BufferUtilizationGroup,
       "ciscoL4L7NpCpuUtilizationGroup": ciscoL4L7NpCpuUtilizationGroup,
       "ciscoL4L7BufferUtilizationGroupRev1": ciscoL4L7BufferUtilizationGroupRev1,
       "ciscoL4L7ResourceNotifGroupRev1": ciscoL4L7ResourceNotifGroupRev1,
       "ciscoL4L7ResourceNotifOnlyObjectsGroup": ciscoL4L7ResourceNotifOnlyObjectsGroup,
       "ciscoL4L7ResourceNotifGroupRev2": ciscoL4L7ResourceNotifGroupRev2,
       "ciscoL4L7ResourceNotifOnlyObjectsGroupExt": ciscoL4L7ResourceNotifOnlyObjectsGroupExt}
)
