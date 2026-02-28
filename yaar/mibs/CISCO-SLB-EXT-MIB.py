# SNMP MIB module (CISCO-SLB-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SLB-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:51 2026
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

(SlbConnectionState,
 SlbPasswordString,
 SlbRealServerState,
 SlbServerString,
 slbEntity,
 slbServerFarmName,
 slbServerFarmTableEntry,
 slbStatsTableEntry,
 slbVirtualServerTableEntry) = mibBuilder.importSymbols(
    "CISCO-SLB-MIB",
    "SlbConnectionState",
    "SlbPasswordString",
    "SlbRealServerState",
    "SlbServerString",
    "slbEntity",
    "slbServerFarmName",
    "slbServerFarmTableEntry",
    "slbStatsTableEntry",
    "slbVirtualServerTableEntry")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoHTTPResponseStatusCode,
 CiscoIpProtocol,
 CiscoPort) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoHTTPResponseStatusCode",
    "CiscoIpProtocol",
    "CiscoPort")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSlbExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254)
)
if mibBuilder.loadTexts:
    ciscoSlbExtMIB.setRevisions(
        ("2008-03-13 00:00",
         "2006-01-20 00:00",
         "2005-02-24 10:00",
         "2002-08-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSlbExtMIB.setLastUpdated("200803130000Z")
if mibBuilder.loadTexts:
    ciscoSlbExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSlbExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoSlbExtMIB.setDescription("The extended MIB for managing Server Load Balancing Manager(s). This MIB extends the SLB management functionality in the CISCO-SLB-MIB. The Cisco Content Switching Module (CSM) product is the first SLB product to support this MIB. SLB: Server Load Balancing. Server load balancing provides for the balancing of packets and connections arriving at the SLB device across a number of other devices, such as real servers, firewalls, or caches. A system containing an SLB device typically exhibits higher performance, scalability, and reliability than any of the devices being load balanced. An SLB device determines how to handle incoming frames and connections according to the contents of incoming data and various configuration options. In determining how to handle incoming data, an SLB device may examine the data at any OSI layer, including Layer 7. This MIB includes instrumentation for the manager-side implementation of the Dynamic Feedback Protocol (DFP). A DFP manager uses the DFP protocol to communicate with DFP agents in order to obtain information about the current load and available capacity of devices. Acronyms and terms: SLB Server Load Balancing VIP Virtual Server IP address NAT Network Address Translation SF Serverfarm FT Fault Tolerance SSL Secure Sockets Layer TLS Transport Layer Security")


# Types definitions


# TEXTUAL-CONVENTIONS



class SlbObjectNameString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )

    if mibBuilder.loadTexts:
        description = "The name of an associated SLB object. All SLB object names are in uppercase."


class SlbFunctionNameString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The label name for a section of the executable script. A section of script is a logical container which includes the executable instructions to perform a certain task. The Tool Command Language (Tcl) is one of the well-defined scripting languages. The language is depending on individual implementation of an SLB device. The scripts will be imported into an SLB system as parts of the user's configurations. The purpose of supporting scripting language is to extend the existing functionalities in a particular SLB implementation. The SlbFunctionNameString must only contain these characters: - lowercase character 'a' to 'z'. - uppercase character 'A' to 'Z'. - numeric character '0' to '9'. - the underscore '_' character."


class SlbUrlString(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The octet string containing the Uniform Resource Locator (URL) information. It is in human-readable form."


class SlbRegularExpression(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A regular expression of length 0 to 255. Regular expressions are typically used for matching fields in Layer 7 data streams, such as URLs or Cookies in HTTP. The following syntax is based on the file name matching algorithm commonly employed in UNIX : '*' matches zero or more characters; '?' matches exactly one character; '\\' means escaped character, e.g., '\\*' matches the character '*'; a bracketed range matches any single character from the range, e.g. [0-9] matches '0', '2', and '9', but not 'a'; a leading ^ in a range means don't match any in the range; '+' matches any sequence of one or more characters; '.' matches any single character; All other characters represent themselves. '\\a' matches alert (ASCII 7); '\\b' matches backspace (ASCII 8); '\\f' matches form-feed (ASCII 12); '\\n' matches newline (ASCII 10); '\\r' matches carriage return (ASCII 13); '\\t' matches tab (ASCII 9); '\\v' matches vertical tab (ASCII 11); '\\0' matches null (ASCII 0); '\\\\' matches backslash; '\\x##' matches the ASCII character whose hexadecimal representation is ##."


class SlbFailAction(TextualConvention, Integer32):
    status = "current"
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
        *(("noAction", 1),
          ("purgeConns", 2),
          ("reassignConns", 3),
          ("undefined", 4))
    )

    if mibBuilder.loadTexts:
        description = "The current action setting for a server farm when a real server has failed. 'noAction' : No additional action besides taking the server out of service. 'purgeConns' : Purge all connections to this real server. 'reassignConns' : Re-assign all connections to another real server. 'undefined' : New action not yet defined."


class SlbIpAdvertise(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("alwaysAdvertise", 1),
          ("activeAdvertise", 2),
          ("undefined", 3))
    )

    if mibBuilder.loadTexts:
        description = "The current advertise option for the virtual server IP address. 'alwaysAdvertise' : Advertise VIP if configured. 'activeAdvertise' : Advertise VIP only if virtual server is active. 'undefined' : New type not yet defined."


class SlbStickyType(TextualConvention, Integer32):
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("srcIpSticky", 1),
          ("httpCookieSticky", 2),
          ("sslSticky", 3),
          ("undefined", 4),
          ("destIpSticky", 5),
          ("srcDestSticky", 6),
          ("httpHeaderSticky", 7))
    )

    if mibBuilder.loadTexts:
        description = "The current type of the Sticky Group. A Sticky Group is a list of rules mapping incoming connection parameters, such as source IP address, to specific real servers. If an incoming connection matches a rule in a Sticky Group, the SLB may 'stick' that connection to the real server specified in the matching rule. 'srcIpSticky' : Stick based on source IP address. 'httpCookieSticky' : Stick based on HTTP Cookie name. 'sslSticky' : Stick based on SSL Session ID. 'undefined' : New sticky type not yet defined. 'destIpSticky' : Stick based on the destination IP address. 'srcDestISticky' : Stick based on the Source and Destionation IP Address. 'httpHeaderSticky' : Stick based on the HTTP Header Name."


class SlbMapType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("notCfgMap", 1),
          ("urlMap", 2),
          ("cookieMap", 3),
          ("headerMap", 4),
          ("returnCodeMap", 5),
          ("undefined", 6))
    )

    if mibBuilder.loadTexts:
        description = "The current type of the Map group. A Map group contains a list of rules matching information in the connection with the HTTP URL, HTTP Cookie, HTTP Header, or HTTP Return Code criteria. 'notCfgMap' : Map type has not been specified. 'urlMap' : HTTP URL matching group. 'cookieMap' : HTTP Cookie matching group. 'headerMap' : HTTP Header field matching group. 'returnCodeMap' : HTTP return code parsing group. 'undefined' : New matching type not yet defined."


class SlbReplicationMode(TextualConvention, Integer32):
    status = "current"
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
        *(("replNone", 1),
          ("replAll", 2),
          ("replConnection", 3),
          ("replStickyData", 4))
    )

    if mibBuilder.loadTexts:
        description = "The current replicating option for the virtual server. 'replNone' : Do not replicate any information. 'replAll' : Replicate connection and sticky information. 'replConnection' : Replicate only the connection information. 'replStickyData' : Replicate only the sticky information."


class SlbProbeAction(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 1),
          ("logAction", 2),
          ("removeAction", 3),
          ("countAction", 4),
          ("undefined", 5))
    )

    if mibBuilder.loadTexts:
        description = "The current action setting for a probing condition or monitoring condition such as the HTTP return code. 'noAction' : No action. 'logAction' : Logging the event. 'removeAction' : Removing the service. 'countAction' : Counting and logging the event. 'undefined' : New action not yet defined."


class SlbVlanType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("clientVlan", 1),
          ("serverVlan", 2),
          ("ftVlan", 3))
    )

    if mibBuilder.loadTexts:
        description = "Each configured SLB VLAN has one of the following types : 'clientVlan' : Client side VLAN interface. 'serverVlan' : Server side VLAN interface. 'ftVlan' : Fault Tolerance VLAN interface."


class SlbFtState(TextualConvention, Integer32):
    status = "current"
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
        *(("notConfigFT", 1),
          ("initializingFT", 2),
          ("activeFT", 3),
          ("standbyFT", 4))
    )

    if mibBuilder.loadTexts:
        description = "The current Fault Tolerance state of the SLB entity. 'notConfigFT' : Was not configured with FT. 'initializingFT' : Initializing Fault Tolerance. 'activeFT' : Active FT peer. 'standbyFT' : Standby FT peer."


class SlbDirectionalMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unidirectional", 1),
          ("bidirectional", 2),
          ("defdirectional", 3))
    )

    if mibBuilder.loadTexts:
        description = "The flow direction type of the traffic destined to a particular Virtual Server. 'unidirectional' : traffic only in one direction. 'bidirectional' : traffic in both directions. 'defdirectional' : UDP traffic is unidirection, TCP and other traffics are bidirectional."


# MIB Managed Objects in the order of their OIDs

_CiscoSlbExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSlbExtMIBNotifs = _CiscoSlbExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 0)
)
_CiscoSlbExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSlbExtMIBObjects = _CiscoSlbExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1)
)
_CslbxStats_ObjectIdentity = ObjectIdentity
cslbxStats = _CslbxStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1)
)
_CslbxStatsTable_Object = MibTable
cslbxStatsTable = _CslbxStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cslbxStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsTable.setDescription("A table of global SLB statistics for all local SLB entities. It contains addition information to the slbStatsTable.")
_CslbxStatsTableEntry_Object = MibTableRow
cslbxStatsTableEntry = _CslbxStatsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cslbxStatsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsTableEntry.setDescription("A list of additional SLB statistics for a particular SLB entity.")
_CslbxStatsServerInitConns_Type = Counter32
_CslbxStatsServerInitConns_Object = MibTableColumn
cslbxStatsServerInitConns = _CslbxStatsServerInitConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 1),
    _CslbxStatsServerInitConns_Type()
)
cslbxStatsServerInitConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsServerInitConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsServerInitConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsServerInitConns.setDescription("The total number of connections initiated by the servers.")
_CslbxStatsServerInitHCConns_Type = Counter64
_CslbxStatsServerInitHCConns_Object = MibTableColumn
cslbxStatsServerInitHCConns = _CslbxStatsServerInitHCConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 2),
    _CslbxStatsServerInitHCConns_Type()
)
cslbxStatsServerInitHCConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsServerInitHCConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsServerInitHCConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsServerInitHCConns.setDescription("The total number of connections initiated by the servers. This is the 64-bit version of cslbxStatsServerInitConns.")
_CslbxStatsCurrConnections_Type = Gauge32
_CslbxStatsCurrConnections_Object = MibTableColumn
cslbxStatsCurrConnections = _CslbxStatsCurrConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 3),
    _CslbxStatsCurrConnections_Type()
)
cslbxStatsCurrConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsCurrConnections.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsCurrConnections.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsCurrConnections.setDescription("The number of connections currently still open.")
_CslbxStatsCurrServerInitConns_Type = Gauge32
_CslbxStatsCurrServerInitConns_Object = MibTableColumn
cslbxStatsCurrServerInitConns = _CslbxStatsCurrServerInitConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 4),
    _CslbxStatsCurrServerInitConns_Type()
)
cslbxStatsCurrServerInitConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsCurrServerInitConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsCurrServerInitConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsCurrServerInitConns.setDescription("The number of server initiated connections currently still open.")
_CslbxStatsFailedConns_Type = Counter32
_CslbxStatsFailedConns_Object = MibTableColumn
cslbxStatsFailedConns = _CslbxStatsFailedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 5),
    _CslbxStatsFailedConns_Type()
)
cslbxStatsFailedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsFailedConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsFailedConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsFailedConns.setDescription("The number of connections that were load balanced to real servers that then failed to respond.")
_CslbxStatsFailedServerInitConns_Type = Counter32
_CslbxStatsFailedServerInitConns_Object = MibTableColumn
cslbxStatsFailedServerInitConns = _CslbxStatsFailedServerInitConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 6),
    _CslbxStatsFailedServerInitConns_Type()
)
cslbxStatsFailedServerInitConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsFailedServerInitConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsFailedServerInitConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsFailedServerInitConns.setDescription("The number of server initiated connections that failed.")
_CslbxStatsL4PolicyConns_Type = Counter32
_CslbxStatsL4PolicyConns_Object = MibTableColumn
cslbxStatsL4PolicyConns = _CslbxStatsL4PolicyConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 7),
    _CslbxStatsL4PolicyConns_Type()
)
cslbxStatsL4PolicyConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsL4PolicyConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsL4PolicyConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsL4PolicyConns.setDescription("The number of connections made to the virtual servers with only layer 4 configuration.")
_CslbxStatsL7PolicyConns_Type = Counter32
_CslbxStatsL7PolicyConns_Object = MibTableColumn
cslbxStatsL7PolicyConns = _CslbxStatsL7PolicyConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 8),
    _CslbxStatsL7PolicyConns_Type()
)
cslbxStatsL7PolicyConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsL7PolicyConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsL7PolicyConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsL7PolicyConns.setDescription("The number of connections made to the virtual servers with some layer 7 configuration.")
_CslbxStatsDroppedL4PolicyConns_Type = Counter32
_CslbxStatsDroppedL4PolicyConns_Object = MibTableColumn
cslbxStatsDroppedL4PolicyConns = _CslbxStatsDroppedL4PolicyConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 9),
    _CslbxStatsDroppedL4PolicyConns_Type()
)
cslbxStatsDroppedL4PolicyConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL4PolicyConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL4PolicyConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL4PolicyConns.setDescription("The number of connections dropped by virtual servers with only layer 4 configuration.")
_CslbxStatsDroppedL7PolicyConns_Type = Counter32
_CslbxStatsDroppedL7PolicyConns_Object = MibTableColumn
cslbxStatsDroppedL7PolicyConns = _CslbxStatsDroppedL7PolicyConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 10),
    _CslbxStatsDroppedL7PolicyConns_Type()
)
cslbxStatsDroppedL7PolicyConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL7PolicyConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL7PolicyConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL7PolicyConns.setDescription("The number of connections dropped by virtual servers with some layer 7 policy.")
_CslbxStatsFtpConns_Type = Counter32
_CslbxStatsFtpConns_Object = MibTableColumn
cslbxStatsFtpConns = _CslbxStatsFtpConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 11),
    _CslbxStatsFtpConns_Type()
)
cslbxStatsFtpConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsFtpConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsFtpConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsFtpConns.setDescription("The number of connections made to virtual servers with the FTP service.")
_CslbxStatsHttpRedirectConns_Type = Counter32
_CslbxStatsHttpRedirectConns_Object = MibTableColumn
cslbxStatsHttpRedirectConns = _CslbxStatsHttpRedirectConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 12),
    _CslbxStatsHttpRedirectConns_Type()
)
cslbxStatsHttpRedirectConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsHttpRedirectConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsHttpRedirectConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsHttpRedirectConns.setDescription("The number of connections made to HTTP redirect servers.")
_CslbxStatsDroppedRedirectConns_Type = Counter32
_CslbxStatsDroppedRedirectConns_Object = MibTableColumn
cslbxStatsDroppedRedirectConns = _CslbxStatsDroppedRedirectConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 13),
    _CslbxStatsDroppedRedirectConns_Type()
)
cslbxStatsDroppedRedirectConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsDroppedRedirectConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsDroppedRedirectConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsDroppedRedirectConns.setDescription("The number of connections dropped by HTTP redirect servers.")
_CslbxStatsNoMatchPolicyRejects_Type = Counter32
_CslbxStatsNoMatchPolicyRejects_Object = MibTableColumn
cslbxStatsNoMatchPolicyRejects = _CslbxStatsNoMatchPolicyRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 14),
    _CslbxStatsNoMatchPolicyRejects_Type()
)
cslbxStatsNoMatchPolicyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsNoMatchPolicyRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsNoMatchPolicyRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsNoMatchPolicyRejects.setDescription("The number of connections rejected because they failed to match any configured policy.")
_CslbxStatsNoCfgPolicyRejects_Type = Counter32
_CslbxStatsNoCfgPolicyRejects_Object = MibTableColumn
cslbxStatsNoCfgPolicyRejects = _CslbxStatsNoCfgPolicyRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 15),
    _CslbxStatsNoCfgPolicyRejects_Type()
)
cslbxStatsNoCfgPolicyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsNoCfgPolicyRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsNoCfgPolicyRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsNoCfgPolicyRejects.setDescription("The number of connections rejected because the matching virtual server was not configured with any policy.")
_CslbxStatsNoActiveServerRejects_Type = Counter32
_CslbxStatsNoActiveServerRejects_Object = MibTableColumn
cslbxStatsNoActiveServerRejects = _CslbxStatsNoActiveServerRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 16),
    _CslbxStatsNoActiveServerRejects_Type()
)
cslbxStatsNoActiveServerRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsNoActiveServerRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsNoActiveServerRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsNoActiveServerRejects.setDescription("The number of connections rejected because the chosen server farm did not have any active servers.")
_CslbxStatsAclDenyRejects_Type = Counter32
_CslbxStatsAclDenyRejects_Object = MibTableColumn
cslbxStatsAclDenyRejects = _CslbxStatsAclDenyRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 17),
    _CslbxStatsAclDenyRejects_Type()
)
cslbxStatsAclDenyRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsAclDenyRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsAclDenyRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsAclDenyRejects.setDescription("The number of connections rejected because the the matching client access list was configured to deny access.")
_CslbxStatsMaxParseLenRejects_Type = Counter32
_CslbxStatsMaxParseLenRejects_Object = MibTableColumn
cslbxStatsMaxParseLenRejects = _CslbxStatsMaxParseLenRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 18),
    _CslbxStatsMaxParseLenRejects_Type()
)
cslbxStatsMaxParseLenRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsMaxParseLenRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsMaxParseLenRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsMaxParseLenRejects.setDescription("The number of connections rejected because the length of an HTTP request or response header exceeded the maximum L7 parse length configured for the matching virtual server.")
_CslbxStatsBadSslFormatRejects_Type = Counter32
_CslbxStatsBadSslFormatRejects_Object = MibTableColumn
cslbxStatsBadSslFormatRejects = _CslbxStatsBadSslFormatRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 19),
    _CslbxStatsBadSslFormatRejects_Type()
)
cslbxStatsBadSslFormatRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsBadSslFormatRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsBadSslFormatRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsBadSslFormatRejects.setDescription("The number of connections rejected because some invalid or unrecognized SSL format was detected.")
_CslbxStatsL7ParserErrorRejects_Type = Counter32
_CslbxStatsL7ParserErrorRejects_Object = MibTableColumn
cslbxStatsL7ParserErrorRejects = _CslbxStatsL7ParserErrorRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 20),
    _CslbxStatsL7ParserErrorRejects_Type()
)
cslbxStatsL7ParserErrorRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsL7ParserErrorRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsL7ParserErrorRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsL7ParserErrorRejects.setDescription("The number of connections rejected because an error occurred while parsing the connection data at Layer 7.")
_CslbxStatsVerMismatchRejects_Type = Counter32
_CslbxStatsVerMismatchRejects_Object = MibTableColumn
cslbxStatsVerMismatchRejects = _CslbxStatsVerMismatchRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 21),
    _CslbxStatsVerMismatchRejects_Type()
)
cslbxStatsVerMismatchRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsVerMismatchRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsVerMismatchRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsVerMismatchRejects.setDescription("The number of connections rejected because the Layer 7 configuration was changed while Layer 7 parsing was occurring on the connection.")
_CslbxStatsOutOfMemoryRejects_Type = Counter32
_CslbxStatsOutOfMemoryRejects_Object = MibTableColumn
cslbxStatsOutOfMemoryRejects = _CslbxStatsOutOfMemoryRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 22),
    _CslbxStatsOutOfMemoryRejects_Type()
)
cslbxStatsOutOfMemoryRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsOutOfMemoryRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsOutOfMemoryRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsOutOfMemoryRejects.setDescription("The number of connections rejected because the SLB module could not allocate the required memory.")
_CslbxStatsTimedOutConnections_Type = Counter32
_CslbxStatsTimedOutConnections_Object = MibTableColumn
cslbxStatsTimedOutConnections = _CslbxStatsTimedOutConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 23),
    _CslbxStatsTimedOutConnections_Type()
)
cslbxStatsTimedOutConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsTimedOutConnections.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsTimedOutConnections.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsTimedOutConnections.setDescription("The number of connections that were terminated because they were idle longer than the configured idle timeout value.")
_CslbxStatsTcpChecksumErrorPkts_Type = Counter32
_CslbxStatsTcpChecksumErrorPkts_Object = MibTableColumn
cslbxStatsTcpChecksumErrorPkts = _CslbxStatsTcpChecksumErrorPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 24),
    _CslbxStatsTcpChecksumErrorPkts_Type()
)
cslbxStatsTcpChecksumErrorPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsTcpChecksumErrorPkts.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsTcpChecksumErrorPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cslbxStatsTcpChecksumErrorPkts.setDescription("The accumulated number of TCP packets which have checksum error.")
_CslbxStatsIpChecksumErrorPkts_Type = Counter32
_CslbxStatsIpChecksumErrorPkts_Object = MibTableColumn
cslbxStatsIpChecksumErrorPkts = _CslbxStatsIpChecksumErrorPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 25),
    _CslbxStatsIpChecksumErrorPkts_Type()
)
cslbxStatsIpChecksumErrorPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsIpChecksumErrorPkts.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsIpChecksumErrorPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cslbxStatsIpChecksumErrorPkts.setDescription("The accumulated number of IP packets which have checksum error.")
_CslbxStatsL4PolicyHCConns_Type = Counter64
_CslbxStatsL4PolicyHCConns_Object = MibTableColumn
cslbxStatsL4PolicyHCConns = _CslbxStatsL4PolicyHCConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 26),
    _CslbxStatsL4PolicyHCConns_Type()
)
cslbxStatsL4PolicyHCConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsL4PolicyHCConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsL4PolicyHCConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsL4PolicyHCConns.setDescription("The number of connections made to the virtual servers with only layer 4 configuration. This object is a 64-bit version of cslbxStatsL4PolicyConns.")
_CslbxStatsL7PolicyHCConns_Type = Counter64
_CslbxStatsL7PolicyHCConns_Object = MibTableColumn
cslbxStatsL7PolicyHCConns = _CslbxStatsL7PolicyHCConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 27),
    _CslbxStatsL7PolicyHCConns_Type()
)
cslbxStatsL7PolicyHCConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsL7PolicyHCConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsL7PolicyHCConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsL7PolicyHCConns.setDescription("The number of connections made to the virtual servers with some layer 7 configuration. This object is a 64-bit version of cslbxStatsL7PolicyConns.")
_CslbxStatsDroppedL4PolicyHCConns_Type = Counter64
_CslbxStatsDroppedL4PolicyHCConns_Object = MibTableColumn
cslbxStatsDroppedL4PolicyHCConns = _CslbxStatsDroppedL4PolicyHCConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 28),
    _CslbxStatsDroppedL4PolicyHCConns_Type()
)
cslbxStatsDroppedL4PolicyHCConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL4PolicyHCConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL4PolicyHCConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL4PolicyHCConns.setDescription("The number of connections dropped by virtual servers with only layer 4 configuration. This object is a 64-bit version of cslbxStatsDroppedL4PolicyConns.")
_CslbxStatsDroppedL7PolicyHCConns_Type = Counter64
_CslbxStatsDroppedL7PolicyHCConns_Object = MibTableColumn
cslbxStatsDroppedL7PolicyHCConns = _CslbxStatsDroppedL7PolicyHCConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 29),
    _CslbxStatsDroppedL7PolicyHCConns_Type()
)
cslbxStatsDroppedL7PolicyHCConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL7PolicyHCConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL7PolicyHCConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsDroppedL7PolicyHCConns.setDescription("The number of connections dropped by virtual servers with some layer 7 configuration. This object is a 64-bit version of cslbxStatsDroppedL7PolicyConns.")
_CslbxStatsNoMatchPolicyHCRejects_Type = Counter64
_CslbxStatsNoMatchPolicyHCRejects_Object = MibTableColumn
cslbxStatsNoMatchPolicyHCRejects = _CslbxStatsNoMatchPolicyHCRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 30),
    _CslbxStatsNoMatchPolicyHCRejects_Type()
)
cslbxStatsNoMatchPolicyHCRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsNoMatchPolicyHCRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsNoMatchPolicyHCRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsNoMatchPolicyHCRejects.setDescription("The number of connections rejected because they failed to match any configured policy. This object is a 64-bit version of cslbxStatsNoMatchPolicyRejects.")
_CslbxStatsNoCfgPolicyHCRejects_Type = Counter64
_CslbxStatsNoCfgPolicyHCRejects_Object = MibTableColumn
cslbxStatsNoCfgPolicyHCRejects = _CslbxStatsNoCfgPolicyHCRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 31),
    _CslbxStatsNoCfgPolicyHCRejects_Type()
)
cslbxStatsNoCfgPolicyHCRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsNoCfgPolicyHCRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsNoCfgPolicyHCRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsNoCfgPolicyHCRejects.setDescription("The number of connections rejected because the matching virtual server was not configured with any policy. This object is a 64-bit version of cslbxStatsNoCfgPolicyRejects.")
_CslbxStatsAclDenyHCRejects_Type = Counter64
_CslbxStatsAclDenyHCRejects_Object = MibTableColumn
cslbxStatsAclDenyHCRejects = _CslbxStatsAclDenyHCRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 32),
    _CslbxStatsAclDenyHCRejects_Type()
)
cslbxStatsAclDenyHCRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsAclDenyHCRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsAclDenyHCRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsAclDenyHCRejects.setDescription("The number of connections rejected because the the matching client access list was configured to deny access. This object is a 64-bit version of cslbxStatsAclDenyRejects.")
_CslbxStatsVerMismatchHCRejects_Type = Counter64
_CslbxStatsVerMismatchHCRejects_Object = MibTableColumn
cslbxStatsVerMismatchHCRejects = _CslbxStatsVerMismatchHCRejects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 1, 1, 1, 33),
    _CslbxStatsVerMismatchHCRejects_Type()
)
cslbxStatsVerMismatchHCRejects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStatsVerMismatchHCRejects.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsVerMismatchHCRejects.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxStatsVerMismatchHCRejects.setDescription("The number of connections rejected because the Layer 7 configuration was changed while Layer 7 parsing was occurring on the connection. This object is a 64-bit version of cslbxStatsVerMismatchRejects.")
_CslbxServerFarms_ObjectIdentity = ObjectIdentity
cslbxServerFarms = _CslbxServerFarms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2)
)
_CslbxServerFarmTable_Object = MibTable
cslbxServerFarmTable = _CslbxServerFarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cslbxServerFarmTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmTable.setDescription("This is a table of server farms, each of which is a group of real servers to be used by SLB for load balancing. It contains additional configurations to the slbSeverFarmTable.")
_CslbxServerFarmTableEntry_Object = MibTableRow
cslbxServerFarmTableEntry = _CslbxServerFarmTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cslbxServerFarmTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmTableEntry.setDescription("Additional configuration parameters about a particular server farm served by a particular local SLB entity.")


class _CslbxServerFarmHashMaskAddrType_Type(InetAddressType):
    """Custom type cslbxServerFarmHashMaskAddrType based on InetAddressType"""
    defaultValue = 1


_CslbxServerFarmHashMaskAddrType_Type.__name__ = "InetAddressType"
_CslbxServerFarmHashMaskAddrType_Object = MibTableColumn
cslbxServerFarmHashMaskAddrType = _CslbxServerFarmHashMaskAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 1),
    _CslbxServerFarmHashMaskAddrType_Type()
)
cslbxServerFarmHashMaskAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmHashMaskAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmHashMaskAddrType.setDescription("The type of address stored in cslbxServerFarmHashMaskAddr.")


class _CslbxServerFarmHashMaskAddr_Type(InetAddress):
    """Custom type cslbxServerFarmHashMaskAddr based on InetAddress"""
    defaultHexValue = "FFFFFFFF"

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxServerFarmHashMaskAddr_Type.__name__ = "InetAddress"
_CslbxServerFarmHashMaskAddr_Object = MibTableColumn
cslbxServerFarmHashMaskAddr = _CslbxServerFarmHashMaskAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 2),
    _CslbxServerFarmHashMaskAddr_Type()
)
cslbxServerFarmHashMaskAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmHashMaskAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmHashMaskAddr.setDescription("The mask value applied to the IP address before performing IP hashing operation.")


class _CslbxServerFarmClientNatPool_Type(SlbObjectNameString):
    """Custom type cslbxServerFarmClientNatPool based on SlbObjectNameString"""
    defaultValue = OctetString("")


_CslbxServerFarmClientNatPool_Type.__name__ = "SlbObjectNameString"
_CslbxServerFarmClientNatPool_Object = MibTableColumn
cslbxServerFarmClientNatPool = _CslbxServerFarmClientNatPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 3),
    _CslbxServerFarmClientNatPool_Type()
)
cslbxServerFarmClientNatPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmClientNatPool.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmClientNatPool.setDescription("The name of the current client NAT pool associated with this server farm.")


class _CslbxServerFarmFailAction_Type(SlbFailAction):
    """Custom type cslbxServerFarmFailAction based on SlbFailAction"""
    defaultValue = 1


_CslbxServerFarmFailAction_Type.__name__ = "SlbFailAction"
_CslbxServerFarmFailAction_Object = MibTableColumn
cslbxServerFarmFailAction = _CslbxServerFarmFailAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 4),
    _CslbxServerFarmFailAction_Type()
)
cslbxServerFarmFailAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmFailAction.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmFailAction.setDescription("The current action assigned to this server farm when a server has failed ARP or health probe.")


class _CslbxServerFarmHttpReturnCodeMap_Type(SlbObjectNameString):
    """Custom type cslbxServerFarmHttpReturnCodeMap based on SlbObjectNameString"""
    defaultValue = OctetString("")


_CslbxServerFarmHttpReturnCodeMap_Type.__name__ = "SlbObjectNameString"
_CslbxServerFarmHttpReturnCodeMap_Object = MibTableColumn
cslbxServerFarmHttpReturnCodeMap = _CslbxServerFarmHttpReturnCodeMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 5),
    _CslbxServerFarmHttpReturnCodeMap_Type()
)
cslbxServerFarmHttpReturnCodeMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmHttpReturnCodeMap.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmHttpReturnCodeMap.setDescription("The name of the HTTP return code checking applied to with this server farm.")


class _CslbxServerFarmInFailedThreshold_Type(Unsigned32):
    """Custom type cslbxServerFarmInFailedThreshold based on Unsigned32"""
    defaultValue = 4294967295


_CslbxServerFarmInFailedThreshold_Type.__name__ = "Unsigned32"
_CslbxServerFarmInFailedThreshold_Object = MibTableColumn
cslbxServerFarmInFailedThreshold = _CslbxServerFarmInFailedThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 6),
    _CslbxServerFarmInFailedThreshold_Type()
)
cslbxServerFarmInFailedThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmInFailedThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmInFailedThreshold.setDescription("The threshold of failed connections before the inband health check taking a server in this farm out-of-service.")


class _CslbxServerFarmInbandResetTimer_Type(TimeInterval):
    """Custom type cslbxServerFarmInbandResetTimer based on TimeInterval"""
    defaultValue = 0


_CslbxServerFarmInbandResetTimer_Type.__name__ = "TimeInterval"
_CslbxServerFarmInbandResetTimer_Object = MibTableColumn
cslbxServerFarmInbandResetTimer = _CslbxServerFarmInbandResetTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 7),
    _CslbxServerFarmInbandResetTimer_Type()
)
cslbxServerFarmInbandResetTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmInbandResetTimer.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmInbandResetTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxServerFarmInbandResetTimer.setDescription("The wait time interval before the inband health check reset a failed server to enable state. The value of zero indicates failed state will never reset.")


class _CslbxServerFarmTransparent_Type(TruthValue):
    """Custom type cslbxServerFarmTransparent based on TruthValue"""
    defaultValue = 2


_CslbxServerFarmTransparent_Type.__name__ = "TruthValue"
_CslbxServerFarmTransparent_Object = MibTableColumn
cslbxServerFarmTransparent = _CslbxServerFarmTransparent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 8),
    _CslbxServerFarmTransparent_Type()
)
cslbxServerFarmTransparent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmTransparent.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmTransparent.setDescription("This object is used for specifying a transparent server farm. In the transparent mode virtual IP Address to Server IP Address translation does not take place. The value 'true' is used for setting it to transparent mode.")


class _CslbxServerFarmSlowStart_Type(Unsigned32):
    """Custom type cslbxServerFarmSlowStart based on Unsigned32"""
    defaultValue = 0


_CslbxServerFarmSlowStart_Type.__name__ = "Unsigned32"
_CslbxServerFarmSlowStart_Object = MibTableColumn
cslbxServerFarmSlowStart = _CslbxServerFarmSlowStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 9),
    _CslbxServerFarmSlowStart_Type()
)
cslbxServerFarmSlowStart.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmSlowStart.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmSlowStart.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxServerFarmSlowStart.setReference("slbServerFarmPredictor is a coulmnar object in slbServerFarmTable defined in CISCO-SLB-MIB.")
if mibBuilder.loadTexts:
    cslbxServerFarmSlowStart.setDescription("This object specifies that the connections to this serverfarm to be in slow start mode. In an environment that uses weighted least connections load balancing, a real server that is placed in service initially has no connections, and could therefore be assigned so many new connections that it becomes overloaded. To prevent such an overload, the slow start feature controls the number of new connections that are directed to a real server that has just been placed in service. This object is applicable if value of slbServerFarmPredictor is 'leastConns'.")


class _CslbxServerFarmHashHeaderName_Type(SnmpAdminString):
    """Custom type cslbxServerFarmHashHeaderName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CslbxServerFarmHashHeaderName_Type.__name__ = "SnmpAdminString"
_CslbxServerFarmHashHeaderName_Object = MibTableColumn
cslbxServerFarmHashHeaderName = _CslbxServerFarmHashHeaderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 10),
    _CslbxServerFarmHashHeaderName_Type()
)
cslbxServerFarmHashHeaderName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmHashHeaderName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmHashHeaderName.setReference("RFC 2616 Hypertext Transfer Protocol -- HTTP/1.1 Section 5.3.")
if mibBuilder.loadTexts:
    cslbxServerFarmHashHeaderName.setDescription("This object specifies the HTTP header name. This object is applicable only if the value of slbServerFarmPredictor is 'headerHash'. Following set of Header Name values are supported for this object: Accept Accept-Charset Accept-Encoding Accept-Language Authorization Cache-Control Connection Content-MD5 Expect, From, Host, If-Match Pragma, Referrer, Transfer-Encoding User-Agent, Via.")


class _CslbxServerFarmHashCookieName_Type(SnmpAdminString):
    """Custom type cslbxServerFarmHashCookieName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CslbxServerFarmHashCookieName_Type.__name__ = "SnmpAdminString"
_CslbxServerFarmHashCookieName_Object = MibTableColumn
cslbxServerFarmHashCookieName = _CslbxServerFarmHashCookieName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 11),
    _CslbxServerFarmHashCookieName_Type()
)
cslbxServerFarmHashCookieName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmHashCookieName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmHashCookieName.setDescription("This object is used for configuring the HTTP Cookie Name. This object is applicable only if the value of slbSererFarmPredictor is 'cookieHash'.")


class _CslbxServerFarmUrlPatternBegin_Type(SnmpAdminString):
    """Custom type cslbxServerFarmUrlPatternBegin based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CslbxServerFarmUrlPatternBegin_Type.__name__ = "SnmpAdminString"
_CslbxServerFarmUrlPatternBegin_Object = MibTableColumn
cslbxServerFarmUrlPatternBegin = _CslbxServerFarmUrlPatternBegin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 12),
    _CslbxServerFarmUrlPatternBegin_Type()
)
cslbxServerFarmUrlPatternBegin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmUrlPatternBegin.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmUrlPatternBegin.setDescription("The sub-string within the URL string at which to start the hashing operation. The hash result will be used in the server farm with predictor 'urlHash'(slbServerFarmPredictor = 'urlHash'). An empty string indicates hashing should start from the beginning of the URL.")


class _CslbxServerFarmUrlPatternEnd_Type(SnmpAdminString):
    """Custom type cslbxServerFarmUrlPatternEnd based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CslbxServerFarmUrlPatternEnd_Type.__name__ = "SnmpAdminString"
_CslbxServerFarmUrlPatternEnd_Object = MibTableColumn
cslbxServerFarmUrlPatternEnd = _CslbxServerFarmUrlPatternEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 13),
    _CslbxServerFarmUrlPatternEnd_Type()
)
cslbxServerFarmUrlPatternEnd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmUrlPatternEnd.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmUrlPatternEnd.setDescription("The sub-string within the URL string at which to end the hashing operation. The hash result will be used in the server farm with predictor 'urlHash'(slbServerFarmPredictor = 'urlHash'). An empty string indicates hashing should stop at the end of the URL.")


class _CslbxServerFarmDescription_Type(SnmpAdminString):
    """Custom type cslbxServerFarmDescription based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CslbxServerFarmDescription_Type.__name__ = "SnmpAdminString"
_CslbxServerFarmDescription_Object = MibTableColumn
cslbxServerFarmDescription = _CslbxServerFarmDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 14),
    _CslbxServerFarmDescription_Type()
)
cslbxServerFarmDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmDescription.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmDescription.setDescription("This object is used for configuring the description of the server farm.")


class _CslbxServerFarmType_Type(Integer32):
    """Custom type cslbxServerFarmType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("redirect", 1),
          ("host", 2))
    )


_CslbxServerFarmType_Type.__name__ = "Integer32"
_CslbxServerFarmType_Object = MibTableColumn
cslbxServerFarmType = _CslbxServerFarmType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 15),
    _CslbxServerFarmType_Type()
)
cslbxServerFarmType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmType.setDescription("This object identifies the type of the serverfarm. The possible values are : redirect(1): Specifies that this server farm is just used for redirecting traffic to new virtual server equivalent. host (2): Specifies typical server farm offering services. This object cannot be changed when the slbServerFarmRowStatus value is 'active'.")


class _CslbxServerFarmState_Type(Integer32):
    """Custom type cslbxServerFarmState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_CslbxServerFarmState_Type.__name__ = "Integer32"
_CslbxServerFarmState_Object = MibTableColumn
cslbxServerFarmState = _CslbxServerFarmState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 1, 1, 16),
    _CslbxServerFarmState_Type()
)
cslbxServerFarmState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxServerFarmState.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmState.setDescription("This object identifies the state of the serverfarm. The possible values are : active (1): Specifies that the serverfarm state is active. A serverfarm will be in the active state when atleast one of the realservers configured in this serverfarm is operationaly up and running. inactive(2): Specifies that the serverfarm state is inactive. A serverfarm will be in the inactive state when none of the realservers configured in this serverfarm is operationaly up and running.")
_CslbxRedirectSvrTable_Object = MibTable
cslbxRedirectSvrTable = _CslbxRedirectSvrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cslbxRedirectSvrTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrTable.setDescription("A table of HTTP redirect servers. Entry attributes may be modified regardless of the value of cslbxRedirectSvrState.")
_CslbxRedirectSvrTableEntry_Object = MibTableRow
cslbxRedirectSvrTableEntry = _CslbxRedirectSvrTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1)
)
cslbxRedirectSvrTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxRedirectSvrFarmName"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxRedirectSvrName"),
)
if mibBuilder.loadTexts:
    cslbxRedirectSvrTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrTableEntry.setDescription("Information about a particular HTTP redirect virtual server in a particular server farm served by a particular local SLB entity.")
_CslbxRedirectSvrFarmName_Type = SlbServerString
_CslbxRedirectSvrFarmName_Object = MibTableColumn
cslbxRedirectSvrFarmName = _CslbxRedirectSvrFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 1),
    _CslbxRedirectSvrFarmName_Type()
)
cslbxRedirectSvrFarmName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxRedirectSvrFarmName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrFarmName.setDescription("Redirect Server's server farm name.")
_CslbxRedirectSvrName_Type = SlbServerString
_CslbxRedirectSvrName_Object = MibTableColumn
cslbxRedirectSvrName = _CslbxRedirectSvrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 2),
    _CslbxRedirectSvrName_Type()
)
cslbxRedirectSvrName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxRedirectSvrName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrName.setDescription("The name of the Redirect Server")
_CslbxRedirectSvrRelocationStr_Type = SlbUrlString
_CslbxRedirectSvrRelocationStr_Object = MibTableColumn
cslbxRedirectSvrRelocationStr = _CslbxRedirectSvrRelocationStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 3),
    _CslbxRedirectSvrRelocationStr_Type()
)
cslbxRedirectSvrRelocationStr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRelocationStr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRelocationStr.setDescription("The relocation URL string sent in the reply of the Redirect Server.")
_CslbxRedirectSvrBackupString_Type = SlbUrlString
_CslbxRedirectSvrBackupString_Object = MibTableColumn
cslbxRedirectSvrBackupString = _CslbxRedirectSvrBackupString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 4),
    _CslbxRedirectSvrBackupString_Type()
)
cslbxRedirectSvrBackupString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrBackupString.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrBackupString.setDescription("The backup string sent in the reply of the Redirect Server when the associated real server is disabled.")


class _CslbxRedirectSvrRedirectCode_Type(Unsigned32):
    """Custom type cslbxRedirectSvrRedirectCode based on Unsigned32"""
    defaultValue = 302


_CslbxRedirectSvrRedirectCode_Type.__name__ = "Unsigned32"
_CslbxRedirectSvrRedirectCode_Object = MibTableColumn
cslbxRedirectSvrRedirectCode = _CslbxRedirectSvrRedirectCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 5),
    _CslbxRedirectSvrRedirectCode_Type()
)
cslbxRedirectSvrRedirectCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRedirectCode.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRedirectCode.setDescription("The HTTP response code sent in the reply by the Redirect Server.")


class _CslbxRedirectSvrRedirectPort_Type(CiscoPort):
    """Custom type cslbxRedirectSvrRedirectPort based on CiscoPort"""
    defaultValue = 80


_CslbxRedirectSvrRedirectPort_Type.__name__ = "CiscoPort"
_CslbxRedirectSvrRedirectPort_Object = MibTableColumn
cslbxRedirectSvrRedirectPort = _CslbxRedirectSvrRedirectPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 6),
    _CslbxRedirectSvrRedirectPort_Type()
)
cslbxRedirectSvrRedirectPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRedirectPort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRedirectPort.setDescription("The TCP port in the HTTP response sent by the Redirect Server. Instead of the original HTTP port (80), the Redirect Server can tell the client to use a different port (like HTTPS) when connection to the redirected URL destination.")


class _CslbxRedirectSvrState_Type(SlbRealServerState):
    """Custom type cslbxRedirectSvrState based on SlbRealServerState"""
    defaultValue = 1


_CslbxRedirectSvrState_Type.__name__ = "SlbRealServerState"
_CslbxRedirectSvrState_Object = MibTableColumn
cslbxRedirectSvrState = _CslbxRedirectSvrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 7),
    _CslbxRedirectSvrState_Type()
)
cslbxRedirectSvrState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrState.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrState.setDescription("The current state of the Redirect Server.")
_CslbxRedirectSvrNumberOfConns_Type = Gauge32
_CslbxRedirectSvrNumberOfConns_Object = MibTableColumn
cslbxRedirectSvrNumberOfConns = _CslbxRedirectSvrNumberOfConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 8),
    _CslbxRedirectSvrNumberOfConns_Type()
)
cslbxRedirectSvrNumberOfConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRedirectSvrNumberOfConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrNumberOfConns.setDescription("The number TCP and UDP connections currently open on this Redirect Server.")


class _CslbxRedirectSvrMaxConns_Type(Unsigned32):
    """Custom type cslbxRedirectSvrMaxConns based on Unsigned32"""
    defaultValue = 4294967295


_CslbxRedirectSvrMaxConns_Type.__name__ = "Unsigned32"
_CslbxRedirectSvrMaxConns_Object = MibTableColumn
cslbxRedirectSvrMaxConns = _CslbxRedirectSvrMaxConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 9),
    _CslbxRedirectSvrMaxConns_Type()
)
cslbxRedirectSvrMaxConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrMaxConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrMaxConns.setDescription("The maximum number of concurrent open connections the SLB will allow on this Redirect Server.")


class _CslbxRedirectSvrAdminWeight_Type(Unsigned32):
    """Custom type cslbxRedirectSvrAdminWeight based on Unsigned32"""
    defaultValue = 8

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CslbxRedirectSvrAdminWeight_Type.__name__ = "Unsigned32"
_CslbxRedirectSvrAdminWeight_Object = MibTableColumn
cslbxRedirectSvrAdminWeight = _CslbxRedirectSvrAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 10),
    _CslbxRedirectSvrAdminWeight_Type()
)
cslbxRedirectSvrAdminWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrAdminWeight.setDescription("The user configured weight of the Redirect Server for the load-balancing algorithms. A weight of zero indicates that no new connections will be assigned to this Redirect Server. Higher weight values indicate to the load-balancing algorithms a higher availability of this Redirect Server to accept more work.")
_CslbxRedirectSvrOperWeight_Type = Gauge32
_CslbxRedirectSvrOperWeight_Object = MibTableColumn
cslbxRedirectSvrOperWeight = _CslbxRedirectSvrOperWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 11),
    _CslbxRedirectSvrOperWeight_Type()
)
cslbxRedirectSvrOperWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRedirectSvrOperWeight.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrOperWeight.setDescription("The actual operating weight of the Redirect Server used by the load-balancing algorithms. This can be adjusted dynamically by DFP. A weight of zero indicates that no new connections will be assigned to this Redirect Server. Higher weight values indicate to the load-balancing algorithms a higher availability of this Redirect Server to accept more work.")
_CslbxRedirectSvrMetric_Type = Unsigned32
_CslbxRedirectSvrMetric_Object = MibTableColumn
cslbxRedirectSvrMetric = _CslbxRedirectSvrMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 12),
    _CslbxRedirectSvrMetric_Type()
)
cslbxRedirectSvrMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRedirectSvrMetric.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrMetric.setDescription("The value used by the least connections load-balancing algorithm. It is the number of connections divided by the actual operating weight. New connections will be given to the server with the smaller metric.")
_CslbxRedirectSvrTotalConns_Type = Counter32
_CslbxRedirectSvrTotalConns_Object = MibTableColumn
cslbxRedirectSvrTotalConns = _CslbxRedirectSvrTotalConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 13),
    _CslbxRedirectSvrTotalConns_Type()
)
cslbxRedirectSvrTotalConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRedirectSvrTotalConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrTotalConns.setDescription("The total number of connections assigned to this Redirect Server since this server was configured.")
_CslbxRedirectSvrHCTotalConns_Type = Counter64
_CslbxRedirectSvrHCTotalConns_Object = MibTableColumn
cslbxRedirectSvrHCTotalConns = _CslbxRedirectSvrHCTotalConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 14),
    _CslbxRedirectSvrHCTotalConns_Type()
)
cslbxRedirectSvrHCTotalConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRedirectSvrHCTotalConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrHCTotalConns.setDescription("The total number of connections assigned to this Redirect Server since this server was configured. This is the 64-bit version of cslbxRedirectSvrTotalConnections.")
_CslbxRedirectSvrRowStatus_Type = RowStatus
_CslbxRedirectSvrRowStatus_Object = MibTableColumn
cslbxRedirectSvrRowStatus = _CslbxRedirectSvrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 2, 1, 15),
    _CslbxRedirectSvrRowStatus_Type()
)
cslbxRedirectSvrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRedirectSvrRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxRedirectSvrTable following the RowStatus textual convention.")
_CslbxServerFarmProbeTable_Object = MibTable
cslbxServerFarmProbeTable = _CslbxServerFarmProbeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cslbxServerFarmProbeTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeTable.setDescription("This is a table of probes in the server farms.")
_CslbxServerFarmProbeTableEntry_Object = MibTableRow
cslbxServerFarmProbeTableEntry = _CslbxServerFarmProbeTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 3, 1)
)
cslbxServerFarmProbeTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxServerFarmProbeFarmName"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxServerFarmProbeProbeName"),
)
if mibBuilder.loadTexts:
    cslbxServerFarmProbeTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeTableEntry.setDescription("Information about a particular probe associated with a particular server farm, served by a particular local SLB entity.")
_CslbxServerFarmProbeFarmName_Type = SlbServerString
_CslbxServerFarmProbeFarmName_Object = MibTableColumn
cslbxServerFarmProbeFarmName = _CslbxServerFarmProbeFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 3, 1, 1),
    _CslbxServerFarmProbeFarmName_Type()
)
cslbxServerFarmProbeFarmName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeFarmName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeFarmName.setDescription("The name the server farm.")
_CslbxServerFarmProbeProbeName_Type = SlbServerString
_CslbxServerFarmProbeProbeName_Object = MibTableColumn
cslbxServerFarmProbeProbeName = _CslbxServerFarmProbeProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 3, 1, 2),
    _CslbxServerFarmProbeProbeName_Type()
)
cslbxServerFarmProbeProbeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeProbeName.setDescription("The name of probe.")
_CslbxServerFarmProbeRowStatus_Type = RowStatus
_CslbxServerFarmProbeRowStatus_Object = MibTableColumn
cslbxServerFarmProbeRowStatus = _CslbxServerFarmProbeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 3, 1, 3),
    _CslbxServerFarmProbeRowStatus_Type()
)
cslbxServerFarmProbeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmProbeRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cslbxServerFarmProbeTable following the RowStatus textual convention.")
_CslbxSfarmHttpReturnCodeTable_Object = MibTable
cslbxSfarmHttpReturnCodeTable = _CslbxSfarmHttpReturnCodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cslbxSfarmHttpReturnCodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpReturnCodeTable.setDescription("This table contains the objects that are related to HTTP return code checking in a server farm.")
_CslbxSfarmHttpReturnCodeEntry_Object = MibTableRow
cslbxSfarmHttpReturnCodeEntry = _CslbxSfarmHttpReturnCodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1)
)
cslbxSfarmHttpReturnCodeEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbServerFarmName"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeMinValue"),
)
if mibBuilder.loadTexts:
    cslbxSfarmHttpReturnCodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpReturnCodeEntry.setDescription("Information about HTTP return code checking for each server farm. The entry contains information on HTTP Retur Code range, Reset Timer and thresholds for taking actions.")
_CslbxSfarmHttpRetCodeMinValue_Type = CiscoHTTPResponseStatusCode
_CslbxSfarmHttpRetCodeMinValue_Object = MibTableColumn
cslbxSfarmHttpRetCodeMinValue = _CslbxSfarmHttpRetCodeMinValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 1),
    _CslbxSfarmHttpRetCodeMinValue_Type()
)
cslbxSfarmHttpRetCodeMinValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeMinValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeMinValue.setReference("RFC 2616 Section 6.1.1 Status Code and Reason Phrase.")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeMinValue.setDescription("This object is used for configuring the minimum value for HTTP return code checking. When HTTP return code checking is configured, the HTTP responses are monitored for all the balanced HTTP connections. By using return code checking, one can ensure that good content is delivered.")


class _CslbxSfarmHttpRetCodeMaxValue_Type(CiscoHTTPResponseStatusCode):
    """Custom type cslbxSfarmHttpRetCodeMaxValue based on CiscoHTTPResponseStatusCode"""
    defaultValue = 100


_CslbxSfarmHttpRetCodeMaxValue_Type.__name__ = "CiscoHTTPResponseStatusCode"
_CslbxSfarmHttpRetCodeMaxValue_Object = MibTableColumn
cslbxSfarmHttpRetCodeMaxValue = _CslbxSfarmHttpRetCodeMaxValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 2),
    _CslbxSfarmHttpRetCodeMaxValue_Type()
)
cslbxSfarmHttpRetCodeMaxValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeMaxValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeMaxValue.setReference("RFC 2616 Section 6.1.1 Status Code and Reason Phrase.")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeMaxValue.setDescription("This object is used for configuring the maximum value for HTTP return error code checking. When HTTP return code checking is configured, the HTTP responses are monitored for all the balanced HTTP connections. By using return code checking, one can ensure that good content is delivered.")
_CslbxSfarmHttpRetCodeActionType_Type = SlbProbeAction
_CslbxSfarmHttpRetCodeActionType_Object = MibTableColumn
cslbxSfarmHttpRetCodeActionType = _CslbxSfarmHttpRetCodeActionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 3),
    _CslbxSfarmHttpRetCodeActionType_Type()
)
cslbxSfarmHttpRetCodeActionType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeActionType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeActionType.setDescription("This object defines what actions will be taken if the HTTP return error code checking is done. The value 'countAction' increments the statistics of the number of occurrences of return codes received. The value 'logAction' specifies where syslog messages are sent when a threshold is reached. The value 'removeAction' specifies where the syslog messages are sent when a threshold is reached and the server is removed from the service.")


class _CslbxSfarmHttpRetCodeThreshold_Type(Unsigned32):
    """Custom type cslbxSfarmHttpRetCodeThreshold based on Unsigned32"""
    defaultValue = 0


_CslbxSfarmHttpRetCodeThreshold_Type.__name__ = "Unsigned32"
_CslbxSfarmHttpRetCodeThreshold_Object = MibTableColumn
cslbxSfarmHttpRetCodeThreshold = _CslbxSfarmHttpRetCodeThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 4),
    _CslbxSfarmHttpRetCodeThreshold_Type()
)
cslbxSfarmHttpRetCodeThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeThreshold.setDescription("This object is used for configuring the number of return code occurrences before the action specified in cslbxServerFarmRetCodeActionType is taken. This object is applicable only if the value of cslbxServerFarmRetCodeActionType is 'logAction' or 'removeAction'.")
_CslbxSfarmHttpRetCodeResetTimer_Type = TimeInterval
_CslbxSfarmHttpRetCodeResetTimer_Object = MibTableColumn
cslbxSfarmHttpRetCodeResetTimer = _CslbxSfarmHttpRetCodeResetTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 5),
    _CslbxSfarmHttpRetCodeResetTimer_Type()
)
cslbxSfarmHttpRetCodeResetTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeResetTimer.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeResetTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeResetTimer.setDescription("The wait time interval before the processing can resume. This object is applicable if the value of This object is applicable only if the value of cslbxServerFarmRetCodeActionType is 'logAction' or 'removeAction'.")


class _CslbxSfarmHttpRetCodeStorageType_Type(StorageType):
    """Custom type cslbxSfarmHttpRetCodeStorageType based on StorageType"""
    defaultValue = 3


_CslbxSfarmHttpRetCodeStorageType_Type.__name__ = "StorageType"
_CslbxSfarmHttpRetCodeStorageType_Object = MibTableColumn
cslbxSfarmHttpRetCodeStorageType = _CslbxSfarmHttpRetCodeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 6),
    _CslbxSfarmHttpRetCodeStorageType_Type()
)
cslbxSfarmHttpRetCodeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeStorageType.setDescription("The storage type for this conceptual row.")
_CslbxSfarmHttpRetCodeRowStatus_Type = RowStatus
_CslbxSfarmHttpRetCodeRowStatus_Object = MibTableColumn
cslbxSfarmHttpRetCodeRowStatus = _CslbxSfarmHttpRetCodeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 4, 1, 7),
    _CslbxSfarmHttpRetCodeRowStatus_Type()
)
cslbxSfarmHttpRetCodeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxSfarmHttpRetCodeRowStatus.setDescription("The object is used for adding/deleting entries in the table. An entry MUST NOT exist in the active state unless all objects in the entry have an appropriate value, as described in the description clause for each writable object. This object may be modified if the associated instance of this object is equal to active(1), notInService(2), or notReady(3). All other writable objects may be modified if the associated instance of this object is equal to notInService(2) or notReady(3).")
_CslbxServerFarmStatsTable_Object = MibTable
cslbxServerFarmStatsTable = _CslbxServerFarmStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cslbxServerFarmStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmStatsTable.setDescription("This table contains the statistics of server farms")
_CslbxServerFarmStatsEntry_Object = MibTableRow
cslbxServerFarmStatsEntry = _CslbxServerFarmStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5, 1)
)
if mibBuilder.loadTexts:
    cslbxServerFarmStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmStatsEntry.setDescription("An entry in cslbxServerFarmStatsTable. Each entry contains statistical information such as current connections, total connections etc.")
_CslbxServerFarmTotalConns_Type = Counter64
_CslbxServerFarmTotalConns_Object = MibTableColumn
cslbxServerFarmTotalConns = _CslbxServerFarmTotalConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5, 1, 1),
    _CslbxServerFarmTotalConns_Type()
)
cslbxServerFarmTotalConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxServerFarmTotalConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmTotalConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxServerFarmTotalConns.setDescription("The total number of connections loadbalanced to all the real servers associated with this server farm.")
_CslbxServerFarmCurrConns_Type = Counter64
_CslbxServerFarmCurrConns_Object = MibTableColumn
cslbxServerFarmCurrConns = _CslbxServerFarmCurrConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5, 1, 2),
    _CslbxServerFarmCurrConns_Type()
)
cslbxServerFarmCurrConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxServerFarmCurrConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmCurrConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxServerFarmCurrConns.setDescription("The total number of active connections loadbalanced to all the real servers associated with this server farm.")
_CslbxServerFarmFailedConns_Type = Counter64
_CslbxServerFarmFailedConns_Object = MibTableColumn
cslbxServerFarmFailedConns = _CslbxServerFarmFailedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5, 1, 3),
    _CslbxServerFarmFailedConns_Type()
)
cslbxServerFarmFailedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxServerFarmFailedConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmFailedConns.setUnits("connections")
if mibBuilder.loadTexts:
    cslbxServerFarmFailedConns.setDescription("The total number of connections failed to all the real servers associated with this server farm. Failure reasons can be Maximum connections reached, Real Server down etc.")
_CslbxServerFarmNumOfTimeFailOvers_Type = Counter32
_CslbxServerFarmNumOfTimeFailOvers_Object = MibTableColumn
cslbxServerFarmNumOfTimeFailOvers = _CslbxServerFarmNumOfTimeFailOvers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5, 1, 4),
    _CslbxServerFarmNumOfTimeFailOvers_Type()
)
cslbxServerFarmNumOfTimeFailOvers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxServerFarmNumOfTimeFailOvers.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmNumOfTimeFailOvers.setDescription("This object contains the value of the number of times a serverfarm has failed over. The failed over state is specified by the cslbxServerFarmState object with a value of inactive(2).")
_CslbxServerFarmNumOfTimeBkInServs_Type = Counter32
_CslbxServerFarmNumOfTimeBkInServs_Object = MibTableColumn
cslbxServerFarmNumOfTimeBkInServs = _CslbxServerFarmNumOfTimeBkInServs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 2, 5, 1, 5),
    _CslbxServerFarmNumOfTimeBkInServs_Type()
)
cslbxServerFarmNumOfTimeBkInServs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxServerFarmNumOfTimeBkInServs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmNumOfTimeBkInServs.setDescription("This object contains the value of the number of times a serverfarm has returned back to inservice after failing over. The inservice state is specified by the cslbxServerFarmState object with a value of active(1).")
_CslbxClientNatPools_ObjectIdentity = ObjectIdentity
cslbxClientNatPools = _CslbxClientNatPools_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3)
)
_CslbxNatPoolTable_Object = MibTable
cslbxNatPoolTable = _CslbxNatPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cslbxNatPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolTable.setDescription("A table of IP NAT pools.")
_CslbxNatPoolEntry_Object = MibTableRow
cslbxNatPoolEntry = _CslbxNatPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1)
)
cslbxNatPoolEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxNatPoolName"),
)
if mibBuilder.loadTexts:
    cslbxNatPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolEntry.setDescription("Information about a particular NAT pool served by a particular local SLB entity.")
_CslbxNatPoolName_Type = SlbServerString
_CslbxNatPoolName_Object = MibTableColumn
cslbxNatPoolName = _CslbxNatPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1, 1),
    _CslbxNatPoolName_Type()
)
cslbxNatPoolName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxNatPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolName.setDescription("The name of the NAT pool.")


class _CslbxNatPoolStartAddressType_Type(InetAddressType):
    """Custom type cslbxNatPoolStartAddressType based on InetAddressType"""
    defaultValue = 1


_CslbxNatPoolStartAddressType_Type.__name__ = "InetAddressType"
_CslbxNatPoolStartAddressType_Object = MibTableColumn
cslbxNatPoolStartAddressType = _CslbxNatPoolStartAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1, 2),
    _CslbxNatPoolStartAddressType_Type()
)
cslbxNatPoolStartAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxNatPoolStartAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolStartAddressType.setDescription("The type of address stored in cslbxNatPoolStartAddress.")


class _CslbxNatPoolStartAddress_Type(InetAddress):
    """Custom type cslbxNatPoolStartAddress based on InetAddress"""
    defaultHexValue = "00000000"

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxNatPoolStartAddress_Type.__name__ = "InetAddress"
_CslbxNatPoolStartAddress_Object = MibTableColumn
cslbxNatPoolStartAddress = _CslbxNatPoolStartAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1, 3),
    _CslbxNatPoolStartAddress_Type()
)
cslbxNatPoolStartAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxNatPoolStartAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolStartAddress.setDescription("The first IP address in this NAT pool.")


class _CslbxNatPoolEndAddressType_Type(InetAddressType):
    """Custom type cslbxNatPoolEndAddressType based on InetAddressType"""
    defaultValue = 1


_CslbxNatPoolEndAddressType_Type.__name__ = "InetAddressType"
_CslbxNatPoolEndAddressType_Object = MibTableColumn
cslbxNatPoolEndAddressType = _CslbxNatPoolEndAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1, 4),
    _CslbxNatPoolEndAddressType_Type()
)
cslbxNatPoolEndAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxNatPoolEndAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolEndAddressType.setDescription("The type of address stored in cslbxNatPoolEndAddress.")


class _CslbxNatPoolEndAddress_Type(InetAddress):
    """Custom type cslbxNatPoolEndAddress based on InetAddress"""
    defaultHexValue = "00000000"

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxNatPoolEndAddress_Type.__name__ = "InetAddress"
_CslbxNatPoolEndAddress_Object = MibTableColumn
cslbxNatPoolEndAddress = _CslbxNatPoolEndAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1, 5),
    _CslbxNatPoolEndAddress_Type()
)
cslbxNatPoolEndAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxNatPoolEndAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolEndAddress.setDescription("The last IP address in this NAT pool.")
_CslbxNatPoolRowStatus_Type = RowStatus
_CslbxNatPoolRowStatus_Object = MibTableColumn
cslbxNatPoolRowStatus = _CslbxNatPoolRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 3, 1, 1, 6),
    _CslbxNatPoolRowStatus_Type()
)
cslbxNatPoolRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxNatPoolRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNatPoolRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cslbxNatPoolTable following the RowStatus textual convention.")
_CslbxStickyObjects_ObjectIdentity = ObjectIdentity
cslbxStickyObjects = _CslbxStickyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4)
)
_CslbxStickyGroupTable_Object = MibTable
cslbxStickyGroupTable = _CslbxStickyGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cslbxStickyGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupTable.setDescription("A table of Sticky Groups.")
_CslbxStickyGroupEntry_Object = MibTableRow
cslbxStickyGroupEntry = _CslbxStickyGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1)
)
cslbxStickyGroupEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStickyGroupId"),
)
if mibBuilder.loadTexts:
    cslbxStickyGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupEntry.setDescription("Information about a particular Sticky Group served by a particular local SLB entity.")
_CslbxStickyGroupId_Type = Unsigned32
_CslbxStickyGroupId_Object = MibTableColumn
cslbxStickyGroupId = _CslbxStickyGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 1),
    _CslbxStickyGroupId_Type()
)
cslbxStickyGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStickyGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupId.setDescription("This Sticky Group's ID.")
_CslbxStickyGroupType_Type = SlbStickyType
_CslbxStickyGroupType_Object = MibTableColumn
cslbxStickyGroupType = _CslbxStickyGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 2),
    _CslbxStickyGroupType_Type()
)
cslbxStickyGroupType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupType.setDescription("This Sticky Group's type.")


class _CslbxStickyGroupMaskAddressType_Type(InetAddressType):
    """Custom type cslbxStickyGroupMaskAddressType based on InetAddressType"""
    defaultValue = 1


_CslbxStickyGroupMaskAddressType_Type.__name__ = "InetAddressType"
_CslbxStickyGroupMaskAddressType_Object = MibTableColumn
cslbxStickyGroupMaskAddressType = _CslbxStickyGroupMaskAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 3),
    _CslbxStickyGroupMaskAddressType_Type()
)
cslbxStickyGroupMaskAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupMaskAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupMaskAddressType.setDescription("The type of address stored in cslbxStickyGroupMaskAddress.")


class _CslbxStickyGroupMaskAddress_Type(InetAddress):
    """Custom type cslbxStickyGroupMaskAddress based on InetAddress"""
    defaultHexValue = "FFFFFFFF"

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxStickyGroupMaskAddress_Type.__name__ = "InetAddress"
_CslbxStickyGroupMaskAddress_Object = MibTableColumn
cslbxStickyGroupMaskAddress = _CslbxStickyGroupMaskAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 4),
    _CslbxStickyGroupMaskAddress_Type()
)
cslbxStickyGroupMaskAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupMaskAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupMaskAddress.setDescription("The network mask used with the ipSticky type. The source IP address will be AND'ed with this mask before inserting into the sticky database.")


class _CslbxStickyGroupCookieName_Type(SnmpAdminString):
    """Custom type cslbxStickyGroupCookieName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CslbxStickyGroupCookieName_Type.__name__ = "SnmpAdminString"
_CslbxStickyGroupCookieName_Object = MibTableColumn
cslbxStickyGroupCookieName = _CslbxStickyGroupCookieName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 5),
    _CslbxStickyGroupCookieName_Type()
)
cslbxStickyGroupCookieName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupCookieName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupCookieName.setDescription("The HTTP Cookie name used with httpCookieSticky type.")
_CslbxStickyGroupStickyTimer_Type = Unsigned32
_CslbxStickyGroupStickyTimer_Object = MibTableColumn
cslbxStickyGroupStickyTimer = _CslbxStickyGroupStickyTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 6),
    _CslbxStickyGroupStickyTimer_Type()
)
cslbxStickyGroupStickyTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupStickyTimer.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupStickyTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    cslbxStickyGroupStickyTimer.setDescription("The length of time a Sticky Group may exist before being automatically removed.")
_CslbxStickyGroupRowStatus_Type = RowStatus
_CslbxStickyGroupRowStatus_Object = MibTableColumn
cslbxStickyGroupRowStatus = _CslbxStickyGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 7),
    _CslbxStickyGroupRowStatus_Type()
)
cslbxStickyGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in cslbxStickyGroupTable following the RowStatus textual convention.")


class _CslbxStickyGroupHeaderName_Type(SnmpAdminString):
    """Custom type cslbxStickyGroupHeaderName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CslbxStickyGroupHeaderName_Type.__name__ = "SnmpAdminString"
_CslbxStickyGroupHeaderName_Object = MibTableColumn
cslbxStickyGroupHeaderName = _CslbxStickyGroupHeaderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 8),
    _CslbxStickyGroupHeaderName_Type()
)
cslbxStickyGroupHeaderName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupHeaderName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupHeaderName.setDescription("This object identifies the HTTP Header name. This is applicable only if the value of cslbxStickyGroupType is 'httpHeaderSticky'.")
_CslbxStickyGroupTimeoutActiveConn_Type = TruthValue
_CslbxStickyGroupTimeoutActiveConn_Object = MibTableColumn
cslbxStickyGroupTimeoutActiveConn = _CslbxStickyGroupTimeoutActiveConn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 9),
    _CslbxStickyGroupTimeoutActiveConn_Type()
)
cslbxStickyGroupTimeoutActiveConn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupTimeoutActiveConn.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupTimeoutActiveConn.setDescription("This object specifies whether the sticky entries to be timed out if active connections exist once the sticky timer expires. If set to 'true', sticky entries will timeout even if connections exist. If set to 'false' sticky entries will not time out if there exist any active connections.")
_CslbxStickyGroupReplicate_Type = TruthValue
_CslbxStickyGroupReplicate_Object = MibTableColumn
cslbxStickyGroupReplicate = _CslbxStickyGroupReplicate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 1, 1, 10),
    _CslbxStickyGroupReplicate_Type()
)
cslbxStickyGroupReplicate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyGroupReplicate.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupReplicate.setDescription("This object enables/disables sticky replication in a redundant configuration.")
_CslbxStickyObjectTable_Object = MibTable
cslbxStickyObjectTable = _CslbxStickyObjectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cslbxStickyObjectTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectTable.setDescription("Table of existing sticky entries. Sticky entries allow related connections to be sent to the same real server on a per client basis. This table supports the Content Switching Module (CSM) feature which is not supported by the slbStickyObjectTable in the CISCO-SLB-MIB.")
_CslbxStickyObjectTableEntry_Object = MibTableRow
cslbxStickyObjectTableEntry = _CslbxStickyObjectTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1)
)
cslbxStickyObjectTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStickyObjectIndex"),
)
if mibBuilder.loadTexts:
    cslbxStickyObjectTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectTableEntry.setDescription("Information about a particular sticky entry by a particular local SLB entity.")
_CslbxStickyObjectIndex_Type = Unsigned32
_CslbxStickyObjectIndex_Object = MibTableColumn
cslbxStickyObjectIndex = _CslbxStickyObjectIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 1),
    _CslbxStickyObjectIndex_Type()
)
cslbxStickyObjectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStickyObjectIndex.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectIndex.setDescription("The sticky entry index.")
_CslbxStickyObjectGroupId_Type = Unsigned32
_CslbxStickyObjectGroupId_Object = MibTableColumn
cslbxStickyObjectGroupId = _CslbxStickyObjectGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 2),
    _CslbxStickyObjectGroupId_Type()
)
cslbxStickyObjectGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStickyObjectGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectGroupId.setDescription("The group ID associated with this sticky entry.")
_CslbxStickyObjectType_Type = SlbStickyType
_CslbxStickyObjectType_Object = MibTableColumn
cslbxStickyObjectType = _CslbxStickyObjectType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 3),
    _CslbxStickyObjectType_Type()
)
cslbxStickyObjectType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStickyObjectType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectType.setDescription("The sticky type of this sticky entry.")
_CslbxStickyObjectSourceInfo_Type = Unsigned32
_CslbxStickyObjectSourceInfo_Object = MibTableColumn
cslbxStickyObjectSourceInfo = _CslbxStickyObjectSourceInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 4),
    _CslbxStickyObjectSourceInfo_Type()
)
cslbxStickyObjectSourceInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStickyObjectSourceInfo.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectSourceInfo.setDescription("The client IP address or hashed of source data used created this sticky entry.")
_CslbxStickyObjectRealAddressType_Type = InetAddressType
_CslbxStickyObjectRealAddressType_Object = MibTableColumn
cslbxStickyObjectRealAddressType = _CslbxStickyObjectRealAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 5),
    _CslbxStickyObjectRealAddressType_Type()
)
cslbxStickyObjectRealAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStickyObjectRealAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectRealAddressType.setDescription("The type of address stored in cslbxStickyObjectRealAddress.")


class _CslbxStickyObjectRealAddress_Type(InetAddress):
    """Custom type cslbxStickyObjectRealAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxStickyObjectRealAddress_Type.__name__ = "InetAddress"
_CslbxStickyObjectRealAddress_Object = MibTableColumn
cslbxStickyObjectRealAddress = _CslbxStickyObjectRealAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 6),
    _CslbxStickyObjectRealAddress_Type()
)
cslbxStickyObjectRealAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStickyObjectRealAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectRealAddress.setDescription("The real server IP address selected for all clients matched this sticky entry.")
_CslbxStickyObjectRealPort_Type = CiscoPort
_CslbxStickyObjectRealPort_Object = MibTableColumn
cslbxStickyObjectRealPort = _CslbxStickyObjectRealPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 2, 1, 7),
    _CslbxStickyObjectRealPort_Type()
)
cslbxStickyObjectRealPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxStickyObjectRealPort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectRealPort.setDescription("The port number of the real server associated with this sticky entry.")
_CslbxStickyGroupExtTable_Object = MibTable
cslbxStickyGroupExtTable = _CslbxStickyGroupExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cslbxStickyGroupExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupExtTable.setDescription("An extension to cslbxStickyGroupTable. This table contains additional objects related to sticky group.")
_CslbxStickyGroupExtEntry_Object = MibTableRow
cslbxStickyGroupExtEntry = _CslbxStickyGroupExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    cslbxStickyGroupExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupExtEntry.setDescription("An entry in this table. Each entry contains offset, value, secondary cookie etc.")
_CslbxStickyOffset_Type = Unsigned32
_CslbxStickyOffset_Object = MibTableColumn
cslbxStickyOffset = _CslbxStickyOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3, 1, 1),
    _CslbxStickyOffset_Type()
)
cslbxStickyOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyOffset.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyOffset.setDescription("This object represents the offset value to specify portion of the cookie/header/SSL-ID to use to 'stick' connections. This object is applicable to following values of cslbxStickyGroupType: 'httpCookieSticky' 'sslSticky' 'httpHeaderSticky'.")
_CslbxStickyLength_Type = Unsigned32
_CslbxStickyLength_Object = MibTableColumn
cslbxStickyLength = _CslbxStickyLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3, 1, 2),
    _CslbxStickyLength_Type()
)
cslbxStickyLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyLength.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyLength.setUnits("Bytes")
if mibBuilder.loadTexts:
    cslbxStickyLength.setDescription("This object represents the length of the value specified in cslbxStickyOffset to maintain sticky connections.")


class _CslbxStickyCookieSecondary_Type(SnmpAdminString):
    """Custom type cslbxStickyCookieSecondary based on SnmpAdminString"""
    defaultValue = OctetString("")


_CslbxStickyCookieSecondary_Type.__name__ = "SnmpAdminString"
_CslbxStickyCookieSecondary_Object = MibTableColumn
cslbxStickyCookieSecondary = _CslbxStickyCookieSecondary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3, 1, 3),
    _CslbxStickyCookieSecondary_Type()
)
cslbxStickyCookieSecondary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyCookieSecondary.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyCookieSecondary.setDescription("This object is used for configuring the alternate cookie name appearing in URL string to stick a connection.")
_CslbxStickyCookieInsertEnable_Type = TruthValue
_CslbxStickyCookieInsertEnable_Object = MibTableColumn
cslbxStickyCookieInsertEnable = _CslbxStickyCookieInsertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3, 1, 4),
    _CslbxStickyCookieInsertEnable_Type()
)
cslbxStickyCookieInsertEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyCookieInsertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyCookieInsertEnable.setDescription("This object enables/disables inserting a cookie. The cookie insert feature enables the device to insert a cookie in the 'Set-Cookie' header in the HTTP response.")
_CslbxStickyCookieExpiryDate_Type = DateAndTime
_CslbxStickyCookieExpiryDate_Object = MibTableColumn
cslbxStickyCookieExpiryDate = _CslbxStickyCookieExpiryDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 4, 3, 1, 5),
    _CslbxStickyCookieExpiryDate_Type()
)
cslbxStickyCookieExpiryDate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStickyCookieExpiryDate.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyCookieExpiryDate.setDescription("This object identifies the valid life time of the cookie. This is the value sent in 'expires=' attribute of 'Set-Cookie' header in the HTTP response.")
_CslbxMaps_ObjectIdentity = ObjectIdentity
cslbxMaps = _CslbxMaps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5)
)
_CslbxMapTable_Object = MibTable
cslbxMapTable = _CslbxMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cslbxMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapTable.setDescription("Table of SLB map groups. A SLB map group contains a list of matching criteria.")
_CslbxMapTableEntry_Object = MibTableRow
cslbxMapTableEntry = _CslbxMapTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 1, 1)
)
cslbxMapTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxMapName"),
)
if mibBuilder.loadTexts:
    cslbxMapTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapTableEntry.setDescription("Information about a particular map group, served by a particular local SLB entity.")
_CslbxMapName_Type = SlbServerString
_CslbxMapName_Object = MibTableColumn
cslbxMapName = _CslbxMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 1, 1, 1),
    _CslbxMapName_Type()
)
cslbxMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxMapName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapName.setDescription("The name of the map group.")


class _CslbxMapType_Type(SlbMapType):
    """Custom type cslbxMapType based on SlbMapType"""
    defaultValue = 1


_CslbxMapType_Type.__name__ = "SlbMapType"
_CslbxMapType_Object = MibTableColumn
cslbxMapType = _CslbxMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 1, 1, 2),
    _CslbxMapType_Type()
)
cslbxMapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxMapType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapType.setDescription("The type of the map group.")
_CslbxMapRowStatus_Type = RowStatus
_CslbxMapRowStatus_Object = MibTableColumn
cslbxMapRowStatus = _CslbxMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 1, 1, 3),
    _CslbxMapRowStatus_Type()
)
cslbxMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxMapTable following the RowStatus textual convention.")
_CslbxHttpExpressionTable_Object = MibTable
cslbxHttpExpressionTable = _CslbxHttpExpressionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cslbxHttpExpressionTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionTable.setDescription("Table of HTTP field and regular expressions.")
_CslbxHttpExpressionTableEntry_Object = MibTableRow
cslbxHttpExpressionTableEntry = _CslbxHttpExpressionTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1)
)
cslbxHttpExpressionTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxHttpExpressionMapName"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxHttpExpressionIndex"),
)
if mibBuilder.loadTexts:
    cslbxHttpExpressionTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionTableEntry.setDescription("Information about a particular HTTP field and the regular expression in a particular map group, served by a particular local SLB entity.")
_CslbxHttpExpressionMapName_Type = SlbServerString
_CslbxHttpExpressionMapName_Object = MibTableColumn
cslbxHttpExpressionMapName = _CslbxHttpExpressionMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1, 1),
    _CslbxHttpExpressionMapName_Type()
)
cslbxHttpExpressionMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxHttpExpressionMapName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionMapName.setDescription("The name of the Map containing this entry. This entry is only valid for cslbxMapType of: 'urlMap', 'cookieMap', or 'headerMap'.")
_CslbxHttpExpressionIndex_Type = Unsigned32
_CslbxHttpExpressionIndex_Object = MibTableColumn
cslbxHttpExpressionIndex = _CslbxHttpExpressionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1, 2),
    _CslbxHttpExpressionIndex_Type()
)
cslbxHttpExpressionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxHttpExpressionIndex.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionIndex.setDescription("The index of this item within a Map group.")
_CslbxHttpExpressionFieldName_Type = SlbRegularExpression
_CslbxHttpExpressionFieldName_Object = MibTableColumn
cslbxHttpExpressionFieldName = _CslbxHttpExpressionFieldName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1, 3),
    _CslbxHttpExpressionFieldName_Type()
)
cslbxHttpExpressionFieldName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpExpressionFieldName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionFieldName.setDescription("The HTTP Cookie Name or Header Name. The SLB device will parse the HTTP packets for this field name. This object is not used for the Map type of 'urlMap', since there is only one HTTP URL field in a HTTP request.")
_CslbxHttpExpressionValue_Type = SlbRegularExpression
_CslbxHttpExpressionValue_Object = MibTableColumn
cslbxHttpExpressionValue = _CslbxHttpExpressionValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1, 4),
    _CslbxHttpExpressionValue_Type()
)
cslbxHttpExpressionValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpExpressionValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionValue.setDescription("The regular expression to match against a HTTP URL, Cookie, or Header field.")
_CslbxHttpExpressionRowStatus_Type = RowStatus
_CslbxHttpExpressionRowStatus_Object = MibTableColumn
cslbxHttpExpressionRowStatus = _CslbxHttpExpressionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1, 5),
    _CslbxHttpExpressionRowStatus_Type()
)
cslbxHttpExpressionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpExpressionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxHttpExpressionTable following the RowStatus textual convention.")


class _CslbxHttpExpressionRequestMethod_Type(SnmpAdminString):
    """Custom type cslbxHttpExpressionRequestMethod based on SnmpAdminString"""
    defaultHexValue = ""


_CslbxHttpExpressionRequestMethod_Type.__name__ = "SnmpAdminString"
_CslbxHttpExpressionRequestMethod_Object = MibTableColumn
cslbxHttpExpressionRequestMethod = _CslbxHttpExpressionRequestMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 2, 1, 6),
    _CslbxHttpExpressionRequestMethod_Type()
)
cslbxHttpExpressionRequestMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpExpressionRequestMethod.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpExpressionRequestMethod.setDescription("The expression string to match against the HTTP request method type string. Some of the standard request methods are: 'GET', 'HEAD', 'POST', 'PUT', 'DELETE', 'TRACE', 'CONNECT', 'OPTIONS'.")
_CslbxHttpReturnCodeTable_Object = MibTable
cslbxHttpReturnCodeTable = _CslbxHttpReturnCodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3)
)
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeTable.setDescription("Table of rules associating ReturnCode maps and intervals of HTTP return codes with actions to perform when particular HTTP return codes are seen in the data stream.")
_CslbxHttpReturnCodeEntry_Object = MibTableRow
cslbxHttpReturnCodeEntry = _CslbxHttpReturnCodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1)
)
cslbxHttpReturnCodeEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeMapName"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeMinValue"),
)
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeEntry.setDescription("Information about the particular action rule in a particular map of type 'returnCodeMap' dealing with a particular range of HTTP return codes, served by a particular local SLB entity.")
_CslbxHttpReturnCodeMapName_Type = SlbServerString
_CslbxHttpReturnCodeMapName_Object = MibTableColumn
cslbxHttpReturnCodeMapName = _CslbxHttpReturnCodeMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 1),
    _CslbxHttpReturnCodeMapName_Type()
)
cslbxHttpReturnCodeMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMapName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMapName.setDescription("The name of the ReturnCode map containing this action rule.")
_CslbxHttpReturnCodeMinValue_Type = Unsigned32
_CslbxHttpReturnCodeMinValue_Object = MibTableColumn
cslbxHttpReturnCodeMinValue = _CslbxHttpReturnCodeMinValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 2),
    _CslbxHttpReturnCodeMinValue_Type()
)
cslbxHttpReturnCodeMinValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMinValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMinValue.setReference("RFC 2616 Section 6.1.1 Status Code and Reason Phrase.")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMinValue.setDescription("The minimum HTTP return code that this rule matches.")


class _CslbxHttpReturnCodeMaxValue_Type(Unsigned32):
    """Custom type cslbxHttpReturnCodeMaxValue based on Unsigned32"""
    defaultValue = 0


_CslbxHttpReturnCodeMaxValue_Type.__name__ = "Unsigned32"
_CslbxHttpReturnCodeMaxValue_Object = MibTableColumn
cslbxHttpReturnCodeMaxValue = _CslbxHttpReturnCodeMaxValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 3),
    _CslbxHttpReturnCodeMaxValue_Type()
)
cslbxHttpReturnCodeMaxValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMaxValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMaxValue.setReference("RFC 2616 Section 6.1.1 Status Code and Reason Phrase.")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeMaxValue.setDescription("The maximum HTTP return code that this rule matches.")


class _CslbxHttpReturnCodeThreshold_Type(Unsigned32):
    """Custom type cslbxHttpReturnCodeThreshold based on Unsigned32"""
    defaultValue = 0


_CslbxHttpReturnCodeThreshold_Type.__name__ = "Unsigned32"
_CslbxHttpReturnCodeThreshold_Object = MibTableColumn
cslbxHttpReturnCodeThreshold = _CslbxHttpReturnCodeThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 4),
    _CslbxHttpReturnCodeThreshold_Type()
)
cslbxHttpReturnCodeThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeThreshold.setDescription("The number of times the return code seen before the action taking place. Once HTTP return codes between cslbxHttpReturnCodeMinValue and cslbxHttpReturnCodeMaxValue, inclusive, have been seen at least cslbxHttpReturnCodeThreshold times, the action specified by cslbxHttpReturnCodeType is taken. The value of zero indicates this object has not been set.")


class _CslbxHttpReturnCodeResetTimer_Type(TimeInterval):
    """Custom type cslbxHttpReturnCodeResetTimer based on TimeInterval"""
    defaultValue = 0


_CslbxHttpReturnCodeResetTimer_Type.__name__ = "TimeInterval"
_CslbxHttpReturnCodeResetTimer_Object = MibTableColumn
cslbxHttpReturnCodeResetTimer = _CslbxHttpReturnCodeResetTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 5),
    _CslbxHttpReturnCodeResetTimer_Type()
)
cslbxHttpReturnCodeResetTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeResetTimer.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeResetTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeResetTimer.setDescription("The time interval before resetting the state of the real server. Once the action associated with this rule is taken, the associated real server state is reset after cslbxHttpReturnCodeResetTimer. The value of zero indicates the state will never reset.")


class _CslbxHttpReturnCodeType_Type(SlbProbeAction):
    """Custom type cslbxHttpReturnCodeType based on SlbProbeAction"""
    defaultValue = 1


_CslbxHttpReturnCodeType_Type.__name__ = "SlbProbeAction"
_CslbxHttpReturnCodeType_Object = MibTableColumn
cslbxHttpReturnCodeType = _CslbxHttpReturnCodeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 6),
    _CslbxHttpReturnCodeType_Type()
)
cslbxHttpReturnCodeType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeType.setDescription("The action associated with this rule.")
_CslbxHttpReturnCodeRowStatus_Type = RowStatus
_CslbxHttpReturnCodeRowStatus_Object = MibTableColumn
cslbxHttpReturnCodeRowStatus = _CslbxHttpReturnCodeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 5, 3, 1, 7),
    _CslbxHttpReturnCodeRowStatus_Type()
)
cslbxHttpReturnCodeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxHttpReturnCodeRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxHttpReturnCodeTable following the RowStatus textual convention.")
_CslbxServerProbes_ObjectIdentity = ObjectIdentity
cslbxServerProbes = _CslbxServerProbes_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6)
)
_CslbxPolicies_ObjectIdentity = ObjectIdentity
cslbxPolicies = _CslbxPolicies_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7)
)
_CslbxPolicyTable_Object = MibTable
cslbxPolicyTable = _CslbxPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cslbxPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyTable.setDescription("Table of load balancing policies.")
_CslbxPolicyTableEntry_Object = MibTableRow
cslbxPolicyTableEntry = _CslbxPolicyTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1)
)
cslbxPolicyTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxPolicyName"),
)
if mibBuilder.loadTexts:
    cslbxPolicyTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyTableEntry.setDescription("Information about a particular policy configured on a particular local SLB entity.")
_CslbxPolicyName_Type = SlbServerString
_CslbxPolicyName_Object = MibTableColumn
cslbxPolicyName = _CslbxPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 1),
    _CslbxPolicyName_Type()
)
cslbxPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyName.setDescription("The name of the policy.")
_CslbxPolicyClientGroupNumber_Type = Unsigned32
_CslbxPolicyClientGroupNumber_Object = MibTableColumn
cslbxPolicyClientGroupNumber = _CslbxPolicyClientGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 2),
    _CslbxPolicyClientGroupNumber_Type()
)
cslbxPolicyClientGroupNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyClientGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyClientGroupNumber.setDescription("The group number of the associated client access list.")
_CslbxPolicyClientGroupName_Type = SlbObjectNameString
_CslbxPolicyClientGroupName_Object = MibTableColumn
cslbxPolicyClientGroupName = _CslbxPolicyClientGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 3),
    _CslbxPolicyClientGroupName_Type()
)
cslbxPolicyClientGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyClientGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyClientGroupName.setDescription("The group name of the associated client access list.")
_CslbxPolicyUrlMap_Type = SlbObjectNameString
_CslbxPolicyUrlMap_Object = MibTableColumn
cslbxPolicyUrlMap = _CslbxPolicyUrlMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 4),
    _CslbxPolicyUrlMap_Type()
)
cslbxPolicyUrlMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyUrlMap.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyUrlMap.setDescription("The name of the associated URL map.")
_CslbxPolicyCookieMap_Type = SlbObjectNameString
_CslbxPolicyCookieMap_Object = MibTableColumn
cslbxPolicyCookieMap = _CslbxPolicyCookieMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 5),
    _CslbxPolicyCookieMap_Type()
)
cslbxPolicyCookieMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyCookieMap.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyCookieMap.setDescription("The name of the associated Cookie map.")
_CslbxPolicyGenericHeaderMap_Type = SlbObjectNameString
_CslbxPolicyGenericHeaderMap_Object = MibTableColumn
cslbxPolicyGenericHeaderMap = _CslbxPolicyGenericHeaderMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 6),
    _CslbxPolicyGenericHeaderMap_Type()
)
cslbxPolicyGenericHeaderMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyGenericHeaderMap.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyGenericHeaderMap.setDescription("The name of the associated generic HTTP header map.")


class _CslbxPolicyStickyGroup_Type(Unsigned32):
    """Custom type cslbxPolicyStickyGroup based on Unsigned32"""
    defaultValue = 0


_CslbxPolicyStickyGroup_Type.__name__ = "Unsigned32"
_CslbxPolicyStickyGroup_Object = MibTableColumn
cslbxPolicyStickyGroup = _CslbxPolicyStickyGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 7),
    _CslbxPolicyStickyGroup_Type()
)
cslbxPolicyStickyGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyStickyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyStickyGroup.setDescription("The number of the associated sticky group. The value '0' indicates no sticky group is associated.")


class _CslbxPolicyDscpEnabled_Type(TruthValue):
    """Custom type cslbxPolicyDscpEnabled based on TruthValue"""
    defaultValue = 2


_CslbxPolicyDscpEnabled_Type.__name__ = "TruthValue"
_CslbxPolicyDscpEnabled_Object = MibTableColumn
cslbxPolicyDscpEnabled = _CslbxPolicyDscpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 8),
    _CslbxPolicyDscpEnabled_Type()
)
cslbxPolicyDscpEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyDscpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyDscpEnabled.setDescription("The current setting for enabling TOS byte stamping. If this is set, the TCP TOS (type-of-service) byte of traffic matching this policy will be stamped with the cslbxPolicyDscpStamping value.")


class _CslbxPolicyDscpStamping_Type(Unsigned32):
    """Custom type cslbxPolicyDscpStamping based on Unsigned32"""
    defaultValue = 0


_CslbxPolicyDscpStamping_Type.__name__ = "Unsigned32"
_CslbxPolicyDscpStamping_Object = MibTableColumn
cslbxPolicyDscpStamping = _CslbxPolicyDscpStamping_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 9),
    _CslbxPolicyDscpStamping_Type()
)
cslbxPolicyDscpStamping.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyDscpStamping.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyDscpStamping.setDescription("The value to be stamped over the TCP TOS (type-of-service) byte.")


class _CslbxPolicyFarmName_Type(SlbObjectNameString):
    """Custom type cslbxPolicyFarmName based on SlbObjectNameString"""
    defaultValue = OctetString("")


_CslbxPolicyFarmName_Type.__name__ = "SlbObjectNameString"
_CslbxPolicyFarmName_Object = MibTableColumn
cslbxPolicyFarmName = _CslbxPolicyFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 10),
    _CslbxPolicyFarmName_Type()
)
cslbxPolicyFarmName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyFarmName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyFarmName.setDescription("The server farm to which a connection matching this policy may be assigned.")
_CslbxPolicyRowStatus_Type = RowStatus
_CslbxPolicyRowStatus_Object = MibTableColumn
cslbxPolicyRowStatus = _CslbxPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 11),
    _CslbxPolicyRowStatus_Type()
)
cslbxPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxPolicyTable following the RowStatus textual convention.")


class _CslbxPolicyBackupFarmName_Type(SlbObjectNameString):
    """Custom type cslbxPolicyBackupFarmName based on SlbObjectNameString"""
    defaultHexValue = ""


_CslbxPolicyBackupFarmName_Type.__name__ = "SlbObjectNameString"
_CslbxPolicyBackupFarmName_Object = MibTableColumn
cslbxPolicyBackupFarmName = _CslbxPolicyBackupFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 12),
    _CslbxPolicyBackupFarmName_Type()
)
cslbxPolicyBackupFarmName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyBackupFarmName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyBackupFarmName.setDescription("The backup server farm to be used in case the primary server farm has no active server.")


class _CslbxPolicyBkFarmStickyEnabled_Type(TruthValue):
    """Custom type cslbxPolicyBkFarmStickyEnabled based on TruthValue"""
    defaultValue = 2


_CslbxPolicyBkFarmStickyEnabled_Type.__name__ = "TruthValue"
_CslbxPolicyBkFarmStickyEnabled_Object = MibTableColumn
cslbxPolicyBkFarmStickyEnabled = _CslbxPolicyBkFarmStickyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 13),
    _CslbxPolicyBkFarmStickyEnabled_Type()
)
cslbxPolicyBkFarmStickyEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyBkFarmStickyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyBkFarmStickyEnabled.setDescription("The current setting for enabling sticky option on the backup server farm.")


class _CslbxPolicyReverseStickyGroup_Type(Unsigned32):
    """Custom type cslbxPolicyReverseStickyGroup based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CslbxPolicyReverseStickyGroup_Type.__name__ = "Unsigned32"
_CslbxPolicyReverseStickyGroup_Object = MibTableColumn
cslbxPolicyReverseStickyGroup = _CslbxPolicyReverseStickyGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 7, 1, 1, 14),
    _CslbxPolicyReverseStickyGroup_Type()
)
cslbxPolicyReverseStickyGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxPolicyReverseStickyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPolicyReverseStickyGroup.setDescription("The group number of the sticky group to be used when inserting reverse sticky entry. The value of zero indicates that reverse sticky is not enabled.")
_CslbxVirtualServers_ObjectIdentity = ObjectIdentity
cslbxVirtualServers = _CslbxVirtualServers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8)
)
_CslbxVirtualServerTable_Object = MibTable
cslbxVirtualServerTable = _CslbxVirtualServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cslbxVirtualServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualServerTable.setDescription("Table of virtual servers. It contains additional configurations for the slbVirtualServerTable.")
_CslbxVirtualServerTableEntry_Object = MibTableRow
cslbxVirtualServerTableEntry = _CslbxVirtualServerTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1)
)
if mibBuilder.loadTexts:
    cslbxVirtualServerTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualServerTableEntry.setDescription("Additional configuration information about a particular virtual server served by a particular local SLB entity.")


class _CslbxVirtualAdvertiseOption_Type(SlbIpAdvertise):
    """Custom type cslbxVirtualAdvertiseOption based on SlbIpAdvertise"""
    defaultValue = 1


_CslbxVirtualAdvertiseOption_Type.__name__ = "SlbIpAdvertise"
_CslbxVirtualAdvertiseOption_Object = MibTableColumn
cslbxVirtualAdvertiseOption = _CslbxVirtualAdvertiseOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 1),
    _CslbxVirtualAdvertiseOption_Type()
)
cslbxVirtualAdvertiseOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualAdvertiseOption.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualAdvertiseOption.setDescription("The advertise option for the virtual IP address. This value and the cslbxVirtualAdvertise value will determine whether and when to add the virtual IP address into the static route table.")


class _CslbxVirtualVlanId_Type(Unsigned32):
    """Custom type cslbxVirtualVlanId based on Unsigned32"""
    defaultValue = 0


_CslbxVirtualVlanId_Type.__name__ = "Unsigned32"
_CslbxVirtualVlanId_Object = MibTableColumn
cslbxVirtualVlanId = _CslbxVirtualVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 2),
    _CslbxVirtualVlanId_Type()
)
cslbxVirtualVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualVlanId.setDescription("The VLAN ID associated with the virtual server. Only traffic from this VLAN may match the virtual server. By default (value of zero), a virtual server may match traffic from any VLAN.")


class _CslbxVirtualReplicationMode_Type(SlbReplicationMode):
    """Custom type cslbxVirtualReplicationMode based on SlbReplicationMode"""
    defaultValue = 1


_CslbxVirtualReplicationMode_Type.__name__ = "SlbReplicationMode"
_CslbxVirtualReplicationMode_Object = MibTableColumn
cslbxVirtualReplicationMode = _CslbxVirtualReplicationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 3),
    _CslbxVirtualReplicationMode_Type()
)
cslbxVirtualReplicationMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualReplicationMode.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualReplicationMode.setDescription("Specifies which information will be replicated from the active device to a standby device in a fault tolerant configuration.")


class _CslbxVirtualPendingTimer_Type(TimeInterval):
    """Custom type cslbxVirtualPendingTimer based on TimeInterval"""
    defaultValue = 3000


_CslbxVirtualPendingTimer_Type.__name__ = "TimeInterval"
_CslbxVirtualPendingTimer_Object = MibTableColumn
cslbxVirtualPendingTimer = _CslbxVirtualPendingTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 4),
    _CslbxVirtualPendingTimer_Type()
)
cslbxVirtualPendingTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualPendingTimer.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualPendingTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxVirtualPendingTimer.setDescription("The length of time before a connection in the pending state gets torn down.")


class _CslbxVirtualL7MaxParseLength_Type(Unsigned32):
    """Custom type cslbxVirtualL7MaxParseLength based on Unsigned32"""
    defaultValue = 600


_CslbxVirtualL7MaxParseLength_Type.__name__ = "Unsigned32"
_CslbxVirtualL7MaxParseLength_Object = MibTableColumn
cslbxVirtualL7MaxParseLength = _CslbxVirtualL7MaxParseLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 5),
    _CslbxVirtualL7MaxParseLength_Type()
)
cslbxVirtualL7MaxParseLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualL7MaxParseLength.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualL7MaxParseLength.setDescription("The maximum number of characters to be parsed for Layer 7 (application level) specific information. If HTTP processing is required on an HTTP request or response with HTTP header length greater than cslbxVirtualL7MaxParseLength, the connection will be rejected and reset.")


class _CslbxVirtualHttpPersistenceSlb_Type(TruthValue):
    """Custom type cslbxVirtualHttpPersistenceSlb based on TruthValue"""
    defaultValue = 1


_CslbxVirtualHttpPersistenceSlb_Type.__name__ = "TruthValue"
_CslbxVirtualHttpPersistenceSlb_Object = MibTableColumn
cslbxVirtualHttpPersistenceSlb = _CslbxVirtualHttpPersistenceSlb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 6),
    _CslbxVirtualHttpPersistenceSlb_Type()
)
cslbxVirtualHttpPersistenceSlb.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualHttpPersistenceSlb.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualHttpPersistenceSlb.setDescription("The setting for load balancing each request in a HTTP 1.1 persistence connection. If set to 'true', the SLB device may direct successive HTTP requests in the same TCP connection to different destinations.")


class _CslbxVirtualURLHashBeginString_Type(SlbRegularExpression):
    """Custom type cslbxVirtualURLHashBeginString based on SlbRegularExpression"""
    defaultValue = OctetString("")


_CslbxVirtualURLHashBeginString_Type.__name__ = "SlbRegularExpression"
_CslbxVirtualURLHashBeginString_Object = MibTableColumn
cslbxVirtualURLHashBeginString = _CslbxVirtualURLHashBeginString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 7),
    _CslbxVirtualURLHashBeginString_Type()
)
cslbxVirtualURLHashBeginString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualURLHashBeginString.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualURLHashBeginString.setDescription("The sub-string within the URL string at which to start the hashing operation. The hash result will be used in the server farm with predictor 'urlHash'. An empty string indicates hashing should begin at the beginning of the URL.")


class _CslbxVirtualURLHashEndString_Type(SlbRegularExpression):
    """Custom type cslbxVirtualURLHashEndString based on SlbRegularExpression"""
    defaultValue = OctetString("")


_CslbxVirtualURLHashEndString_Type.__name__ = "SlbRegularExpression"
_CslbxVirtualURLHashEndString_Object = MibTableColumn
cslbxVirtualURLHashEndString = _CslbxVirtualURLHashEndString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 8),
    _CslbxVirtualURLHashEndString_Type()
)
cslbxVirtualURLHashEndString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualURLHashEndString.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualURLHashEndString.setDescription("The sub-string within the URL string at which to end the hashing operation. The hash result will be used in the server farm with predictor 'urlHash'. An empty string indicates hashing should end at the end of the URL.")


class _CslbxVirtualMaxConns_Type(Unsigned32):
    """Custom type cslbxVirtualMaxConns based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CslbxVirtualMaxConns_Type.__name__ = "Unsigned32"
_CslbxVirtualMaxConns_Object = MibTableColumn
cslbxVirtualMaxConns = _CslbxVirtualMaxConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 9),
    _CslbxVirtualMaxConns_Type()
)
cslbxVirtualMaxConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualMaxConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualMaxConns.setDescription("The maximum number of connections can be concurrently opened to this virtual server. The value of zero indicates that there is no upper limit of connections to this virtual server.")


class _CslbxVirtualOwnerName_Type(SlbObjectNameString):
    """Custom type cslbxVirtualOwnerName based on SlbObjectNameString"""
    defaultHexValue = ""


_CslbxVirtualOwnerName_Type.__name__ = "SlbObjectNameString"
_CslbxVirtualOwnerName_Object = MibTableColumn
cslbxVirtualOwnerName = _CslbxVirtualOwnerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 10),
    _CslbxVirtualOwnerName_Type()
)
cslbxVirtualOwnerName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualOwnerName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualOwnerName.setDescription("The name of the associated Owner.")


class _CslbxVirtualFlowMode_Type(SlbDirectionalMode):
    """Custom type cslbxVirtualFlowMode based on SlbDirectionalMode"""
    defaultValue = 3


_CslbxVirtualFlowMode_Type.__name__ = "SlbDirectionalMode"
_CslbxVirtualFlowMode_Object = MibTableColumn
cslbxVirtualFlowMode = _CslbxVirtualFlowMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 11),
    _CslbxVirtualFlowMode_Type()
)
cslbxVirtualFlowMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualFlowMode.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualFlowMode.setDescription("The direction of the traffic flowing through the SLB device.")


class _CslbxVirtualSSLStickyOffset_Type(Unsigned32):
    """Custom type cslbxVirtualSSLStickyOffset based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_CslbxVirtualSSLStickyOffset_Type.__name__ = "Unsigned32"
_CslbxVirtualSSLStickyOffset_Object = MibTableColumn
cslbxVirtualSSLStickyOffset = _CslbxVirtualSSLStickyOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 12),
    _CslbxVirtualSSLStickyOffset_Type()
)
cslbxVirtualSSLStickyOffset.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualSSLStickyOffset.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualSSLStickyOffset.setUnits("bytes")
if mibBuilder.loadTexts:
    cslbxVirtualSSLStickyOffset.setDescription("The number of bytes offset into the SSL session ID where the sticky data started.")


class _CslbxVirtualSSLStickyLength_Type(Unsigned32):
    """Custom type cslbxVirtualSSLStickyLength based on Unsigned32"""
    defaultValue = 32

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CslbxVirtualSSLStickyLength_Type.__name__ = "Unsigned32"
_CslbxVirtualSSLStickyLength_Object = MibTableColumn
cslbxVirtualSSLStickyLength = _CslbxVirtualSSLStickyLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 13),
    _CslbxVirtualSSLStickyLength_Type()
)
cslbxVirtualSSLStickyLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualSSLStickyLength.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualSSLStickyLength.setUnits("bytes")
if mibBuilder.loadTexts:
    cslbxVirtualSSLStickyLength.setDescription("The number of bytes of SSL session ID to be used as sticky data.")


class _CslbxVirtualReverseStickyGroup_Type(Unsigned32):
    """Custom type cslbxVirtualReverseStickyGroup based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CslbxVirtualReverseStickyGroup_Type.__name__ = "Unsigned32"
_CslbxVirtualReverseStickyGroup_Object = MibTableColumn
cslbxVirtualReverseStickyGroup = _CslbxVirtualReverseStickyGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 14),
    _CslbxVirtualReverseStickyGroup_Type()
)
cslbxVirtualReverseStickyGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualReverseStickyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualReverseStickyGroup.setDescription("The group number of the sticky group to be used when inserting reverse sticky entry. The value of zero indicates that reverse sticky is not enabled.")


class _CslbxVirtualBackupFarmName_Type(SlbObjectNameString):
    """Custom type cslbxVirtualBackupFarmName based on SlbObjectNameString"""
    defaultHexValue = ""


_CslbxVirtualBackupFarmName_Type.__name__ = "SlbObjectNameString"
_CslbxVirtualBackupFarmName_Object = MibTableColumn
cslbxVirtualBackupFarmName = _CslbxVirtualBackupFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 15),
    _CslbxVirtualBackupFarmName_Type()
)
cslbxVirtualBackupFarmName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualBackupFarmName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualBackupFarmName.setDescription("The backup server farm to be used in case the primary server farm has no active server.")


class _CslbxVirtualBkFarmStickyEnabled_Type(TruthValue):
    """Custom type cslbxVirtualBkFarmStickyEnabled based on TruthValue"""
    defaultValue = 2


_CslbxVirtualBkFarmStickyEnabled_Type.__name__ = "TruthValue"
_CslbxVirtualBkFarmStickyEnabled_Object = MibTableColumn
cslbxVirtualBkFarmStickyEnabled = _CslbxVirtualBkFarmStickyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 1, 1, 16),
    _CslbxVirtualBkFarmStickyEnabled_Type()
)
cslbxVirtualBkFarmStickyEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVirtualBkFarmStickyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualBkFarmStickyEnabled.setDescription("The current setting for enabling sticky option on the backup server farm.")
_CslbxRuleTable_Object = MibTable
cslbxRuleTable = _CslbxRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2)
)
if mibBuilder.loadTexts:
    cslbxRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleTable.setDescription("This table provides the function to apply the policies to the virtual servers. Using different policies, the SLB can direct traffic matching different patterns to different server farms.")
_CslbxRuleEntry_Object = MibTableRow
cslbxRuleEntry = _CslbxRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1)
)
cslbxRuleEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxRuleVirtualServerName"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxRulePolicyName"),
)
if mibBuilder.loadTexts:
    cslbxRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleEntry.setDescription("This entry links one SLB policy to a virtual server. If the status of associated cslbxRuleVirtualServerName or the status of associated cslbxRulePolicyName is not active, the status of this entry cannot be active.")
_CslbxRuleVirtualServerName_Type = SlbServerString
_CslbxRuleVirtualServerName_Object = MibTableColumn
cslbxRuleVirtualServerName = _CslbxRuleVirtualServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 1),
    _CslbxRuleVirtualServerName_Type()
)
cslbxRuleVirtualServerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxRuleVirtualServerName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleVirtualServerName.setDescription("The name of the associated virtual server.")
_CslbxRulePolicyName_Type = SlbServerString
_CslbxRulePolicyName_Object = MibTableColumn
cslbxRulePolicyName = _CslbxRulePolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 2),
    _CslbxRulePolicyName_Type()
)
cslbxRulePolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxRulePolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRulePolicyName.setDescription("The name of the associated SLB policy.")
_CslbxRuleCurrentConnections_Type = Gauge32
_CslbxRuleCurrentConnections_Object = MibTableColumn
cslbxRuleCurrentConnections = _CslbxRuleCurrentConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 3),
    _CslbxRuleCurrentConnections_Type()
)
cslbxRuleCurrentConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleCurrentConnections.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleCurrentConnections.setDescription("The current number of open connections that matched this SLB policy.")
_CslbxRuleTotalConnections_Type = Counter32
_CslbxRuleTotalConnections_Object = MibTableColumn
cslbxRuleTotalConnections = _CslbxRuleTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 4),
    _CslbxRuleTotalConnections_Type()
)
cslbxRuleTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleTotalConnections.setDescription("The total number of connections that ever matched this SLB policy.")
_CslbxRuleHCTotalConnections_Type = Counter64
_CslbxRuleHCTotalConnections_Object = MibTableColumn
cslbxRuleHCTotalConnections = _CslbxRuleHCTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 5),
    _CslbxRuleHCTotalConnections_Type()
)
cslbxRuleHCTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalConnections.setDescription("The total number of connections that ever matched this SLB policy. This is the 64-bit version of cslbxRuleTotalConnections.")
_CslbxRuleTotalClientPackets_Type = Counter32
_CslbxRuleTotalClientPackets_Object = MibTableColumn
cslbxRuleTotalClientPackets = _CslbxRuleTotalClientPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 6),
    _CslbxRuleTotalClientPackets_Type()
)
cslbxRuleTotalClientPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleTotalClientPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleTotalClientPackets.setDescription("The total number of packets ever sent by the client to the server on a connection that matched this SLB policy.")
_CslbxRuleHCTotalClientPackets_Type = Counter64
_CslbxRuleHCTotalClientPackets_Object = MibTableColumn
cslbxRuleHCTotalClientPackets = _CslbxRuleHCTotalClientPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 7),
    _CslbxRuleHCTotalClientPackets_Type()
)
cslbxRuleHCTotalClientPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalClientPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalClientPackets.setDescription("The total number of packets ever sent by the client to the server on a connection that matched this SLB policy. This is the 64-bit version of cslbxRuleTotalClientPackets.")
_CslbxRuleTotalServerPackets_Type = Counter32
_CslbxRuleTotalServerPackets_Object = MibTableColumn
cslbxRuleTotalServerPackets = _CslbxRuleTotalServerPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 8),
    _CslbxRuleTotalServerPackets_Type()
)
cslbxRuleTotalServerPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleTotalServerPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleTotalServerPackets.setDescription("The total number of packets ever sent by the server to the client on a connection that matched this SLB policy.")
_CslbxRuleHCTotalServerPackets_Type = Counter64
_CslbxRuleHCTotalServerPackets_Object = MibTableColumn
cslbxRuleHCTotalServerPackets = _CslbxRuleHCTotalServerPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 9),
    _CslbxRuleHCTotalServerPackets_Type()
)
cslbxRuleHCTotalServerPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalServerPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalServerPackets.setDescription("The total number of packets ever sent by the server to the client on a connection that matched this SLB policy. This is the 64-bit version of cslbxRuleTotalServerPackets.")
_CslbxRuleRowStatus_Type = RowStatus
_CslbxRuleRowStatus_Object = MibTableColumn
cslbxRuleRowStatus = _CslbxRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 10),
    _CslbxRuleRowStatus_Type()
)
cslbxRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxRuleTable following the RowStatus textual convention.")
_CslbxRuleTotalClientOctets_Type = Counter32
_CslbxRuleTotalClientOctets_Object = MibTableColumn
cslbxRuleTotalClientOctets = _CslbxRuleTotalClientOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 11),
    _CslbxRuleTotalClientOctets_Type()
)
cslbxRuleTotalClientOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleTotalClientOctets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleTotalClientOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cslbxRuleTotalClientOctets.setDescription("The total number of octets ever sent by the client to the server on a connection that matched this SLB policy.")
_CslbxRuleHCTotalClientOctets_Type = Counter64
_CslbxRuleHCTotalClientOctets_Object = MibTableColumn
cslbxRuleHCTotalClientOctets = _CslbxRuleHCTotalClientOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 12),
    _CslbxRuleHCTotalClientOctets_Type()
)
cslbxRuleHCTotalClientOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalClientOctets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalClientOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalClientOctets.setDescription("The total number of octets ever sent by the client to the server on a connection that matched this SLB policy. This is the 64-bit version of cslbxRuleTotalClientOctets.")
_CslbxRuleTotalServerOctets_Type = Counter32
_CslbxRuleTotalServerOctets_Object = MibTableColumn
cslbxRuleTotalServerOctets = _CslbxRuleTotalServerOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 13),
    _CslbxRuleTotalServerOctets_Type()
)
cslbxRuleTotalServerOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleTotalServerOctets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleTotalServerOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cslbxRuleTotalServerOctets.setDescription("The total number of octets ever sent by the server to the client on a connection that matched this SLB policy.")
_CslbxRuleHCTotalServerOctets_Type = Counter64
_CslbxRuleHCTotalServerOctets_Object = MibTableColumn
cslbxRuleHCTotalServerOctets = _CslbxRuleHCTotalServerOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 8, 2, 1, 14),
    _CslbxRuleHCTotalServerOctets_Type()
)
cslbxRuleHCTotalServerOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalServerOctets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalServerOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cslbxRuleHCTotalServerOctets.setDescription("The total number of octets ever sent by the server to the client on a connection that matched this SLB policy. This is the 64-bit version of cslbxRuleTotalServerOctets.")
_CslbxVlans_ObjectIdentity = ObjectIdentity
cslbxVlans = _CslbxVlans_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9)
)
_CslbxVlanTable_Object = MibTable
cslbxVlanTable = _CslbxVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cslbxVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanTable.setDescription("This table provides the configuration of VLANs configured on the SLB.")
_CslbxVlanEntry_Object = MibTableRow
cslbxVlanEntry = _CslbxVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1)
)
cslbxVlanEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxVlanId"),
)
if mibBuilder.loadTexts:
    cslbxVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanEntry.setDescription("This entry is for configuring the VLAN on the SLB device.")
_CslbxVlanId_Type = Unsigned32
_CslbxVlanId_Object = MibTableColumn
cslbxVlanId = _CslbxVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 1),
    _CslbxVlanId_Type()
)
cslbxVlanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanId.setDescription("The 802.1q VLAN ID of this VLAN.")
_CslbxVlanType_Type = SlbVlanType
_CslbxVlanType_Object = MibTableColumn
cslbxVlanType = _CslbxVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 2),
    _CslbxVlanType_Type()
)
cslbxVlanType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVlanType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanType.setDescription("The type of this VLAN.")


class _CslbxVlanAddressType_Type(InetAddressType):
    """Custom type cslbxVlanAddressType based on InetAddressType"""
    defaultValue = 1


_CslbxVlanAddressType_Type.__name__ = "InetAddressType"
_CslbxVlanAddressType_Object = MibTableColumn
cslbxVlanAddressType = _CslbxVlanAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 3),
    _CslbxVlanAddressType_Type()
)
cslbxVlanAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVlanAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanAddressType.setDescription("The type of address stored in cslbxVlanAddress.")


class _CslbxVlanAddress_Type(InetAddress):
    """Custom type cslbxVlanAddress based on InetAddress"""
    defaultHexValue = "00000000"

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxVlanAddress_Type.__name__ = "InetAddress"
_CslbxVlanAddress_Object = MibTableColumn
cslbxVlanAddress = _CslbxVlanAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 4),
    _CslbxVlanAddress_Type()
)
cslbxVlanAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVlanAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanAddress.setDescription("The IP address of this VLAN interface.")


class _CslbxVlanMaskAddressType_Type(InetAddressType):
    """Custom type cslbxVlanMaskAddressType based on InetAddressType"""
    defaultValue = 1


_CslbxVlanMaskAddressType_Type.__name__ = "InetAddressType"
_CslbxVlanMaskAddressType_Object = MibTableColumn
cslbxVlanMaskAddressType = _CslbxVlanMaskAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 5),
    _CslbxVlanMaskAddressType_Type()
)
cslbxVlanMaskAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVlanMaskAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanMaskAddressType.setDescription("The type of address stored in cslbxVlanMaskAddress.")


class _CslbxVlanMaskAddress_Type(InetAddress):
    """Custom type cslbxVlanMaskAddress based on InetAddress"""
    defaultHexValue = "00000000"

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxVlanMaskAddress_Type.__name__ = "InetAddress"
_CslbxVlanMaskAddress_Object = MibTableColumn
cslbxVlanMaskAddress = _CslbxVlanMaskAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 6),
    _CslbxVlanMaskAddress_Type()
)
cslbxVlanMaskAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVlanMaskAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanMaskAddress.setDescription("The network mask for this VLAN interface.")
_CslbxVlanRowStatus_Type = RowStatus
_CslbxVlanRowStatus_Object = MibTableColumn
cslbxVlanRowStatus = _CslbxVlanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 1, 1, 7),
    _CslbxVlanRowStatus_Type()
)
cslbxVlanRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxVlanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlanRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cslbxVlanTable following the RowStatus textual convention.")
_CslbxAliasAddrTable_Object = MibTable
cslbxAliasAddrTable = _CslbxAliasAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 2)
)
if mibBuilder.loadTexts:
    cslbxAliasAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxAliasAddrTable.setDescription("This table provides the configuration of alias IP addresses on the SLB device. The SLB device will respond to an ARP request for alias IP addresses if the ARP request arrives on the configured VLAN. A given VLAN may be associated with multiple alias IP addresses.")
_CslbxAliasAddrEntry_Object = MibTableRow
cslbxAliasAddrEntry = _CslbxAliasAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 2, 1)
)
cslbxAliasAddrEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxAliasAddrVlanId"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxAliasAddrAddressType"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxAliasAddrAddress"),
)
if mibBuilder.loadTexts:
    cslbxAliasAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxAliasAddrEntry.setDescription("This entry is for configuring an alias IP address on the SLB device.")
_CslbxAliasAddrVlanId_Type = Unsigned32
_CslbxAliasAddrVlanId_Object = MibTableColumn
cslbxAliasAddrVlanId = _CslbxAliasAddrVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 2, 1, 1),
    _CslbxAliasAddrVlanId_Type()
)
cslbxAliasAddrVlanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxAliasAddrVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxAliasAddrVlanId.setDescription("The VLAN ID associated with this alias address.")
_CslbxAliasAddrAddressType_Type = InetAddressType
_CslbxAliasAddrAddressType_Object = MibTableColumn
cslbxAliasAddrAddressType = _CslbxAliasAddrAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 2, 1, 2),
    _CslbxAliasAddrAddressType_Type()
)
cslbxAliasAddrAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxAliasAddrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxAliasAddrAddressType.setDescription("The type of address stored in cslbxAliasAddrAddress.")


class _CslbxAliasAddrAddress_Type(InetAddress):
    """Custom type cslbxAliasAddrAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CslbxAliasAddrAddress_Type.__name__ = "InetAddress"
_CslbxAliasAddrAddress_Object = MibTableColumn
cslbxAliasAddrAddress = _CslbxAliasAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 2, 1, 3),
    _CslbxAliasAddrAddress_Type()
)
cslbxAliasAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxAliasAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxAliasAddrAddress.setDescription("The alias IP address itself.")
_CslbxAliasAddrRowStatus_Type = RowStatus
_CslbxAliasAddrRowStatus_Object = MibTableColumn
cslbxAliasAddrRowStatus = _CslbxAliasAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 2, 1, 4),
    _CslbxAliasAddrRowStatus_Type()
)
cslbxAliasAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxAliasAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxAliasAddrRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cslbxAliasAddrTable following the RowStatus textual convention.")
_CslbxStaticRouteTable_Object = MibTable
cslbxStaticRouteTable = _CslbxStaticRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3)
)
if mibBuilder.loadTexts:
    cslbxStaticRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteTable.setDescription("This table provides the configuration of static routes on the SLB device.")
_CslbxStaticRouteEntry_Object = MibTableRow
cslbxStaticRouteEntry = _CslbxStaticRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1)
)
cslbxStaticRouteEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteVlanId"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteSubnetAddrType"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteSubnetAddr"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteMaskAddrType"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteMaskAddr"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteGatewayAddrType"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxStaticRouteGatewayAddr"),
)
if mibBuilder.loadTexts:
    cslbxStaticRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteEntry.setDescription("This entry is for configuring the static route used by the SLB device. The SLB device will accept multiple destination gateways for the same route. The SLB should able to pick an active gateway for a given route. In some case, the SLB device can load-balancing among the gateways of the same route.")
_CslbxStaticRouteVlanId_Type = Unsigned32
_CslbxStaticRouteVlanId_Object = MibTableColumn
cslbxStaticRouteVlanId = _CslbxStaticRouteVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 1),
    _CslbxStaticRouteVlanId_Type()
)
cslbxStaticRouteVlanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteVlanId.setDescription("The VLAN ID associated with this route.")
_CslbxStaticRouteSubnetAddrType_Type = InetAddressType
_CslbxStaticRouteSubnetAddrType_Object = MibTableColumn
cslbxStaticRouteSubnetAddrType = _CslbxStaticRouteSubnetAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 2),
    _CslbxStaticRouteSubnetAddrType_Type()
)
cslbxStaticRouteSubnetAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteSubnetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteSubnetAddrType.setDescription("The type of address stored in cslbxStaticRouteSubnetAddr.")


class _CslbxStaticRouteSubnetAddr_Type(InetAddress):
    """Custom type cslbxStaticRouteSubnetAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CslbxStaticRouteSubnetAddr_Type.__name__ = "InetAddress"
_CslbxStaticRouteSubnetAddr_Object = MibTableColumn
cslbxStaticRouteSubnetAddr = _CslbxStaticRouteSubnetAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 3),
    _CslbxStaticRouteSubnetAddr_Type()
)
cslbxStaticRouteSubnetAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteSubnetAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteSubnetAddr.setDescription("The IP subnet of this route.")
_CslbxStaticRouteMaskAddrType_Type = InetAddressType
_CslbxStaticRouteMaskAddrType_Object = MibTableColumn
cslbxStaticRouteMaskAddrType = _CslbxStaticRouteMaskAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 4),
    _CslbxStaticRouteMaskAddrType_Type()
)
cslbxStaticRouteMaskAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteMaskAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteMaskAddrType.setDescription("The type of address stored in cslbxStaticRouteMaskAddr.")


class _CslbxStaticRouteMaskAddr_Type(InetAddress):
    """Custom type cslbxStaticRouteMaskAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CslbxStaticRouteMaskAddr_Type.__name__ = "InetAddress"
_CslbxStaticRouteMaskAddr_Object = MibTableColumn
cslbxStaticRouteMaskAddr = _CslbxStaticRouteMaskAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 5),
    _CslbxStaticRouteMaskAddr_Type()
)
cslbxStaticRouteMaskAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteMaskAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteMaskAddr.setDescription("The IP network mask of this route.")
_CslbxStaticRouteGatewayAddrType_Type = InetAddressType
_CslbxStaticRouteGatewayAddrType_Object = MibTableColumn
cslbxStaticRouteGatewayAddrType = _CslbxStaticRouteGatewayAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 6),
    _CslbxStaticRouteGatewayAddrType_Type()
)
cslbxStaticRouteGatewayAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteGatewayAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteGatewayAddrType.setDescription("The type of address stored in cslbxStaticRouteGatewayAddr.")


class _CslbxStaticRouteGatewayAddr_Type(InetAddress):
    """Custom type cslbxStaticRouteGatewayAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CslbxStaticRouteGatewayAddr_Type.__name__ = "InetAddress"
_CslbxStaticRouteGatewayAddr_Object = MibTableColumn
cslbxStaticRouteGatewayAddr = _CslbxStaticRouteGatewayAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 7),
    _CslbxStaticRouteGatewayAddr_Type()
)
cslbxStaticRouteGatewayAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxStaticRouteGatewayAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteGatewayAddr.setDescription("The IP address of the next hop gateway.")
_CslbxStaticRouteRowStatus_Type = RowStatus
_CslbxStaticRouteRowStatus_Object = MibTableColumn
cslbxStaticRouteRowStatus = _CslbxStaticRouteRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 9, 3, 1, 8),
    _CslbxStaticRouteRowStatus_Type()
)
cslbxStaticRouteRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxStaticRouteRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStaticRouteRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cslbxStaticRouteTable following the RowStatus textual convention.")
_CslbxFaultTolerance_ObjectIdentity = ObjectIdentity
cslbxFaultTolerance = _CslbxFaultTolerance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10)
)
_CslbxFtTable_Object = MibTable
cslbxFtTable = _CslbxFtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cslbxFtTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTable.setDescription("Table of Fault Tolerance settings.")
_CslbxFtTableEntry_Object = MibTableRow
cslbxFtTableEntry = _CslbxFtTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1)
)
cslbxFtTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
)
if mibBuilder.loadTexts:
    cslbxFtTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTableEntry.setDescription("Information about Fault Tolerance settings for a particular local SLB entity.")


class _CslbxFtGroupId_Type(Unsigned32):
    """Custom type cslbxFtGroupId based on Unsigned32"""
    defaultValue = 0


_CslbxFtGroupId_Type.__name__ = "Unsigned32"
_CslbxFtGroupId_Object = MibTableColumn
cslbxFtGroupId = _CslbxFtGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 1),
    _CslbxFtGroupId_Type()
)
cslbxFtGroupId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtGroupId.setDescription("The Fault Tolerance group number.")


class _CslbxFtVlanId_Type(Unsigned32):
    """Custom type cslbxFtVlanId based on Unsigned32"""
    defaultValue = 0


_CslbxFtVlanId_Type.__name__ = "Unsigned32"
_CslbxFtVlanId_Object = MibTableColumn
cslbxFtVlanId = _CslbxFtVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 2),
    _CslbxFtVlanId_Type()
)
cslbxFtVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtVlanId.setDescription("The VLAN ID used by this Fault Tolerance group.")


class _CslbxFtPreempt_Type(TruthValue):
    """Custom type cslbxFtPreempt based on TruthValue"""
    defaultValue = 2


_CslbxFtPreempt_Type.__name__ = "TruthValue"
_CslbxFtPreempt_Object = MibTableColumn
cslbxFtPreempt = _CslbxFtPreempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 3),
    _CslbxFtPreempt_Type()
)
cslbxFtPreempt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtPreempt.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtPreempt.setDescription("The preemption setting for this Fault Tolerance group.")


class _CslbxFtPriority_Type(Unsigned32):
    """Custom type cslbxFtPriority based on Unsigned32"""
    defaultValue = 10


_CslbxFtPriority_Type.__name__ = "Unsigned32"
_CslbxFtPriority_Object = MibTableColumn
cslbxFtPriority = _CslbxFtPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 4),
    _CslbxFtPriority_Type()
)
cslbxFtPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtPriority.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtPriority.setDescription("The priority value of this SLB device for the Fault Tolerance group.")


class _CslbxFtHeartBeatTimer_Type(TimeInterval):
    """Custom type cslbxFtHeartBeatTimer based on TimeInterval"""
    defaultValue = 100


_CslbxFtHeartBeatTimer_Type.__name__ = "TimeInterval"
_CslbxFtHeartBeatTimer_Object = MibTableColumn
cslbxFtHeartBeatTimer = _CslbxFtHeartBeatTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 5),
    _CslbxFtHeartBeatTimer_Type()
)
cslbxFtHeartBeatTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtHeartBeatTimer.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtHeartBeatTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxFtHeartBeatTimer.setDescription("The time interval of sending the keep-alive messages to the peer in the Fault Tolerance group.")


class _CslbxFtFailThreshold_Type(Unsigned32):
    """Custom type cslbxFtFailThreshold based on Unsigned32"""
    defaultValue = 3


_CslbxFtFailThreshold_Type.__name__ = "Unsigned32"
_CslbxFtFailThreshold_Object = MibTableColumn
cslbxFtFailThreshold = _CslbxFtFailThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 6),
    _CslbxFtFailThreshold_Type()
)
cslbxFtFailThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtFailThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtFailThreshold.setDescription("The threshold for failing over to the standby SLB. If a standby SLB device has not received a keep-alive message from an active SLB device within cslbxFtFailThreshold consecutive periods of length cslbxFtHeartBeatTimer, the standby will become active.")
_CslbxFtState_Type = SlbFtState
_CslbxFtState_Object = MibTableColumn
cslbxFtState = _CslbxFtState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 7),
    _CslbxFtState_Type()
)
cslbxFtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtState.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtState.setDescription("The current Fault Tolerance state of this SLB device.")
_CslbxFtStateChangeTime_Type = TimeStamp
_CslbxFtStateChangeTime_Object = MibTableColumn
cslbxFtStateChangeTime = _CslbxFtStateChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 8),
    _CslbxFtStateChangeTime_Type()
)
cslbxFtStateChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtStateChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtStateChangeTime.setDescription("The time of the last change in the current Fault Tolerance state of the SLB device.")
_CslbxFtRxHeartBeatMsgs_Type = Counter32
_CslbxFtRxHeartBeatMsgs_Object = MibTableColumn
cslbxFtRxHeartBeatMsgs = _CslbxFtRxHeartBeatMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 9),
    _CslbxFtRxHeartBeatMsgs_Type()
)
cslbxFtRxHeartBeatMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtRxHeartBeatMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRxHeartBeatMsgs.setDescription("The number of the keep-alive messages ever received by this SLB device.")
_CslbxFtTxHeartBeatMsgs_Type = Counter32
_CslbxFtTxHeartBeatMsgs_Object = MibTableColumn
cslbxFtTxHeartBeatMsgs = _CslbxFtTxHeartBeatMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 10),
    _CslbxFtTxHeartBeatMsgs_Type()
)
cslbxFtTxHeartBeatMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtTxHeartBeatMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTxHeartBeatMsgs.setDescription("The number of the keep-alive messages ever sent by this SLB device.")
_CslbxFtRxUpdateMsgs_Type = Counter32
_CslbxFtRxUpdateMsgs_Object = MibTableColumn
cslbxFtRxUpdateMsgs = _CslbxFtRxUpdateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 11),
    _CslbxFtRxUpdateMsgs_Type()
)
cslbxFtRxUpdateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtRxUpdateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRxUpdateMsgs.setDescription("The number of the state update (sticky) messages ever received by this SLB device.")
_CslbxFtTxUpdateMsgs_Type = Counter32
_CslbxFtTxUpdateMsgs_Object = MibTableColumn
cslbxFtTxUpdateMsgs = _CslbxFtTxUpdateMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 12),
    _CslbxFtTxUpdateMsgs_Type()
)
cslbxFtTxUpdateMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtTxUpdateMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTxUpdateMsgs.setDescription("The number of the state update (sticky) messages ever sent by this SLB device.")
_CslbxFtRxCoupMsgs_Type = Counter32
_CslbxFtRxCoupMsgs_Object = MibTableColumn
cslbxFtRxCoupMsgs = _CslbxFtRxCoupMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 13),
    _CslbxFtRxCoupMsgs_Type()
)
cslbxFtRxCoupMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtRxCoupMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRxCoupMsgs.setDescription("The number of master override messages ever received by this SLB device.")
_CslbxFtTxCoupMsgs_Type = Counter32
_CslbxFtTxCoupMsgs_Object = MibTableColumn
cslbxFtTxCoupMsgs = _CslbxFtTxCoupMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 14),
    _CslbxFtTxCoupMsgs_Type()
)
cslbxFtTxCoupMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtTxCoupMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTxCoupMsgs.setDescription("The number of master override messages ever sent by this SLB device.")
_CslbxFtRxElectMsgs_Type = Counter32
_CslbxFtRxElectMsgs_Object = MibTableColumn
cslbxFtRxElectMsgs = _CslbxFtRxElectMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 15),
    _CslbxFtRxElectMsgs_Type()
)
cslbxFtRxElectMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtRxElectMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRxElectMsgs.setDescription("The number of the master election messages ever received by this SLB device.")
_CslbxFtTxElectMsgs_Type = Counter32
_CslbxFtTxElectMsgs_Object = MibTableColumn
cslbxFtTxElectMsgs = _CslbxFtTxElectMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 16),
    _CslbxFtTxElectMsgs_Type()
)
cslbxFtTxElectMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtTxElectMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTxElectMsgs.setDescription("The number of the master election messages ever sent by this SLB device.")
_CslbxFtRxConnReplMsgs_Type = Counter32
_CslbxFtRxConnReplMsgs_Object = MibTableColumn
cslbxFtRxConnReplMsgs = _CslbxFtRxConnReplMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 17),
    _CslbxFtRxConnReplMsgs_Type()
)
cslbxFtRxConnReplMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtRxConnReplMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRxConnReplMsgs.setDescription("The number of the connection replication messages ever received by this SLB device.")
_CslbxFtTxConnReplMsgs_Type = Counter32
_CslbxFtTxConnReplMsgs_Object = MibTableColumn
cslbxFtTxConnReplMsgs = _CslbxFtTxConnReplMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 18),
    _CslbxFtTxConnReplMsgs_Type()
)
cslbxFtTxConnReplMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtTxConnReplMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtTxConnReplMsgs.setDescription("The number of the connection replication messages ever sent by this SLB device.")
_CslbxFtRxPackets_Type = Counter32
_CslbxFtRxPackets_Object = MibTableColumn
cslbxFtRxPackets = _CslbxFtRxPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 19),
    _CslbxFtRxPackets_Type()
)
cslbxFtRxPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtRxPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRxPackets.setDescription("The total number of Fault Tolerance messages ever received by this SLB device.")
_CslbxFtDropPackets_Type = Counter32
_CslbxFtDropPackets_Object = MibTableColumn
cslbxFtDropPackets = _CslbxFtDropPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 20),
    _CslbxFtDropPackets_Type()
)
cslbxFtDropPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtDropPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtDropPackets.setDescription("The total number of Fault Tolerance messages ever dropped by this SLB device.")
_CslbxFtDuplPackets_Type = Counter32
_CslbxFtDuplPackets_Object = MibTableColumn
cslbxFtDuplPackets = _CslbxFtDuplPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 21),
    _CslbxFtDuplPackets_Type()
)
cslbxFtDuplPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtDuplPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtDuplPackets.setDescription("The total number of duplicate Fault Tolerance messages ever received by this SLB device.")
_CslbxFtXsumErrPackets_Type = Counter32
_CslbxFtXsumErrPackets_Object = MibTableColumn
cslbxFtXsumErrPackets = _CslbxFtXsumErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 22),
    _CslbxFtXsumErrPackets_Type()
)
cslbxFtXsumErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtXsumErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtXsumErrPackets.setDescription("The total number of Fault Tolerance messages with a checksum error ever received by this SLB device.")
_CslbxFtBuffErrPackets_Type = Counter32
_CslbxFtBuffErrPackets_Object = MibTableColumn
cslbxFtBuffErrPackets = _CslbxFtBuffErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 23),
    _CslbxFtBuffErrPackets_Type()
)
cslbxFtBuffErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxFtBuffErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtBuffErrPackets.setDescription("The total number of Fault Tolerance messages dropped by this SLB device due to insufficient buffer memory.")
_CslbxFtRowStatus_Type = RowStatus
_CslbxFtRowStatus_Object = MibTableColumn
cslbxFtRowStatus = _CslbxFtRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 10, 1, 1, 24),
    _CslbxFtRowStatus_Type()
)
cslbxFtRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxFtRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in cslbxFtTable following the RowStatus textual convention.")
_CslbxXmlConfig_ObjectIdentity = ObjectIdentity
cslbxXmlConfig = _CslbxXmlConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11)
)
_CslbxXmlConfigTable_Object = MibTable
cslbxXmlConfigTable = _CslbxXmlConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1)
)
if mibBuilder.loadTexts:
    cslbxXmlConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigTable.setDescription("Table of XML interface settings.")
_CslbxXmlConfigTableEntry_Object = MibTableRow
cslbxXmlConfigTableEntry = _CslbxXmlConfigTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1)
)
cslbxXmlConfigTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
)
if mibBuilder.loadTexts:
    cslbxXmlConfigTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigTableEntry.setDescription("Information about XML interface settings for a particular local SLB entity.")


class _CslbxXmlConfigEnabled_Type(TruthValue):
    """Custom type cslbxXmlConfigEnabled based on TruthValue"""
    defaultValue = 2


_CslbxXmlConfigEnabled_Type.__name__ = "TruthValue"
_CslbxXmlConfigEnabled_Object = MibTableColumn
cslbxXmlConfigEnabled = _CslbxXmlConfigEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 1),
    _CslbxXmlConfigEnabled_Type()
)
cslbxXmlConfigEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigEnabled.setDescription("The current setting for enabling XML interface. If this is set, the XML configuration is enabled for this SLB instance.")


class _CslbxXmlConfigVlanId_Type(Unsigned32):
    """Custom type cslbxXmlConfigVlanId based on Unsigned32"""
    defaultValue = 0


_CslbxXmlConfigVlanId_Type.__name__ = "Unsigned32"
_CslbxXmlConfigVlanId_Object = MibTableColumn
cslbxXmlConfigVlanId = _CslbxXmlConfigVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 2),
    _CslbxXmlConfigVlanId_Type()
)
cslbxXmlConfigVlanId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigVlanId.setDescription("The VLAN ID on which to accept requests for configuration via XML. If it set to zero, then connection from any VLAN is acceptable.")


class _CslbxXmlConfigListeningPort_Type(CiscoPort):
    """Custom type cslbxXmlConfigListeningPort based on CiscoPort"""
    defaultValue = 80


_CslbxXmlConfigListeningPort_Type.__name__ = "CiscoPort"
_CslbxXmlConfigListeningPort_Object = MibTableColumn
cslbxXmlConfigListeningPort = _CslbxXmlConfigListeningPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 3),
    _CslbxXmlConfigListeningPort_Type()
)
cslbxXmlConfigListeningPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigListeningPort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigListeningPort.setDescription("The TCP port on which this SLB instance listens for XML configuration requests.")
_CslbxXmlConfigRowStatus_Type = RowStatus
_CslbxXmlConfigRowStatus_Object = MibTableColumn
cslbxXmlConfigRowStatus = _CslbxXmlConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 4),
    _CslbxXmlConfigRowStatus_Type()
)
cslbxXmlConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in cslbxXmlConfigTable following the RowStatus textual convention.")


class _CslbxXmlConfigUserName_Type(SlbObjectNameString):
    """Custom type cslbxXmlConfigUserName based on SlbObjectNameString"""
    defaultHexValue = ""


_CslbxXmlConfigUserName_Type.__name__ = "SlbObjectNameString"
_CslbxXmlConfigUserName_Object = MibTableColumn
cslbxXmlConfigUserName = _CslbxXmlConfigUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 5),
    _CslbxXmlConfigUserName_Type()
)
cslbxXmlConfigUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigUserName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigUserName.setDescription("The required username for the purpose of validating the XML request.")


class _CslbxXmlConfigPassword_Type(SlbPasswordString):
    """Custom type cslbxXmlConfigPassword based on SlbPasswordString"""
    defaultHexValue = ""


_CslbxXmlConfigPassword_Type.__name__ = "SlbPasswordString"
_CslbxXmlConfigPassword_Object = MibTableColumn
cslbxXmlConfigPassword = _CslbxXmlConfigPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 6),
    _CslbxXmlConfigPassword_Type()
)
cslbxXmlConfigPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigPassword.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigPassword.setDescription("The required password for the purpose of validating the XML request.")


class _CslbxXmlConfigClientGroupNumber_Type(Unsigned32):
    """Custom type cslbxXmlConfigClientGroupNumber based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CslbxXmlConfigClientGroupNumber_Type.__name__ = "Unsigned32"
_CslbxXmlConfigClientGroupNumber_Object = MibTableColumn
cslbxXmlConfigClientGroupNumber = _CslbxXmlConfigClientGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 7),
    _CslbxXmlConfigClientGroupNumber_Type()
)
cslbxXmlConfigClientGroupNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigClientGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigClientGroupNumber.setDescription("The group number of the associated client access list.")


class _CslbxXmlConfigClientGroupName_Type(SlbObjectNameString):
    """Custom type cslbxXmlConfigClientGroupName based on SlbObjectNameString"""
    defaultHexValue = ""


_CslbxXmlConfigClientGroupName_Type.__name__ = "SlbObjectNameString"
_CslbxXmlConfigClientGroupName_Object = MibTableColumn
cslbxXmlConfigClientGroupName = _CslbxXmlConfigClientGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 11, 1, 1, 8),
    _CslbxXmlConfigClientGroupName_Type()
)
cslbxXmlConfigClientGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxXmlConfigClientGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigClientGroupName.setDescription("The group name of the associated client access list.")
_CslbxConnections_ObjectIdentity = ObjectIdentity
cslbxConnections = _CslbxConnections_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12)
)
_CslbxConnTable_Object = MibTable
cslbxConnTable = _CslbxConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1)
)
if mibBuilder.loadTexts:
    cslbxConnTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnTable.setDescription("Table of Extended Connections being load-balanced by SLB. This table supports the Content Switching Module (CSM) feature which is not supported by the slbConnectionTable in the CISCO-SLB-MIB.")
_CslbxConnTableEntry_Object = MibTableRow
cslbxConnTableEntry = _CslbxConnTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1)
)
cslbxConnTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxConnIndex"),
)
if mibBuilder.loadTexts:
    cslbxConnTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnTableEntry.setDescription("A list of Extended Connections for a particular local SLB entity.")
_CslbxConnIndex_Type = Unsigned32
_CslbxConnIndex_Object = MibTableColumn
cslbxConnIndex = _CslbxConnIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 1),
    _CslbxConnIndex_Type()
)
cslbxConnIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxConnIndex.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnIndex.setDescription("The index to internal structures for the Extended Connection.")
_CslbxConnInDestAddrType_Type = InetAddressType
_CslbxConnInDestAddrType_Object = MibTableColumn
cslbxConnInDestAddrType = _CslbxConnInDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 2),
    _CslbxConnInDestAddrType_Type()
)
cslbxConnInDestAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnInDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnInDestAddrType.setDescription("The type of address stored in cslbxConnInDestAddr.")


class _CslbxConnInDestAddr_Type(InetAddress):
    """Custom type cslbxConnInDestAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxConnInDestAddr_Type.__name__ = "InetAddress"
_CslbxConnInDestAddr_Object = MibTableColumn
cslbxConnInDestAddr = _CslbxConnInDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 3),
    _CslbxConnInDestAddr_Type()
)
cslbxConnInDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnInDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnInDestAddr.setDescription("The destination IP address of the incoming request.")
_CslbxConnInDestPort_Type = CiscoPort
_CslbxConnInDestPort_Object = MibTableColumn
cslbxConnInDestPort = _CslbxConnInDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 4),
    _CslbxConnInDestPort_Type()
)
cslbxConnInDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnInDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnInDestPort.setDescription("The destination port of the incoming request.")
_CslbxConnInSourceAddrType_Type = InetAddressType
_CslbxConnInSourceAddrType_Object = MibTableColumn
cslbxConnInSourceAddrType = _CslbxConnInSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 5),
    _CslbxConnInSourceAddrType_Type()
)
cslbxConnInSourceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnInSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnInSourceAddrType.setDescription("The type of address stored in cslbxConnInSourceAddr.")


class _CslbxConnInSourceAddr_Type(InetAddress):
    """Custom type cslbxConnInSourceAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxConnInSourceAddr_Type.__name__ = "InetAddress"
_CslbxConnInSourceAddr_Object = MibTableColumn
cslbxConnInSourceAddr = _CslbxConnInSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 6),
    _CslbxConnInSourceAddr_Type()
)
cslbxConnInSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnInSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnInSourceAddr.setDescription("The source IP address of the incoming request.")
_CslbxConnInSourcePort_Type = CiscoPort
_CslbxConnInSourcePort_Object = MibTableColumn
cslbxConnInSourcePort = _CslbxConnInSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 7),
    _CslbxConnInSourcePort_Type()
)
cslbxConnInSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnInSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnInSourcePort.setDescription("The source port of the incoming request.")
_CslbxConnProtocol_Type = CiscoIpProtocol
_CslbxConnProtocol_Object = MibTableColumn
cslbxConnProtocol = _CslbxConnProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 8),
    _CslbxConnProtocol_Type()
)
cslbxConnProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnProtocol.setDescription("The IP protocol for the Extended Conn.")
_CslbxConnOutDestAddrType_Type = InetAddressType
_CslbxConnOutDestAddrType_Object = MibTableColumn
cslbxConnOutDestAddrType = _CslbxConnOutDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 9),
    _CslbxConnOutDestAddrType_Type()
)
cslbxConnOutDestAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnOutDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnOutDestAddrType.setDescription("The type of address stored in cslbxConnOutDestIpAddr.")


class _CslbxConnOutDestAddr_Type(InetAddress):
    """Custom type cslbxConnOutDestAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxConnOutDestAddr_Type.__name__ = "InetAddress"
_CslbxConnOutDestAddr_Object = MibTableColumn
cslbxConnOutDestAddr = _CslbxConnOutDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 10),
    _CslbxConnOutDestAddr_Type()
)
cslbxConnOutDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnOutDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnOutDestAddr.setDescription("The destination IP address of the load-balanced Extended Conn.")
_CslbxConnOutDestPort_Type = CiscoPort
_CslbxConnOutDestPort_Object = MibTableColumn
cslbxConnOutDestPort = _CslbxConnOutDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 11),
    _CslbxConnOutDestPort_Type()
)
cslbxConnOutDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnOutDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnOutDestPort.setDescription("The destination port of the load-balanced Extended Conn.")
_CslbxConnOutSourceAddrType_Type = InetAddressType
_CslbxConnOutSourceAddrType_Object = MibTableColumn
cslbxConnOutSourceAddrType = _CslbxConnOutSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 12),
    _CslbxConnOutSourceAddrType_Type()
)
cslbxConnOutSourceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnOutSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnOutSourceAddrType.setDescription("The type of address stored in cslbxConnOutSourceAddr.")


class _CslbxConnOutSourceAddr_Type(InetAddress):
    """Custom type cslbxConnOutSourceAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxConnOutSourceAddr_Type.__name__ = "InetAddress"
_CslbxConnOutSourceAddr_Object = MibTableColumn
cslbxConnOutSourceAddr = _CslbxConnOutSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 13),
    _CslbxConnOutSourceAddr_Type()
)
cslbxConnOutSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnOutSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnOutSourceAddr.setDescription("The source IP address of the load-balanced Extended Conn.")
_CslbxConnOutSourcePort_Type = CiscoPort
_CslbxConnOutSourcePort_Object = MibTableColumn
cslbxConnOutSourcePort = _CslbxConnOutSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 14),
    _CslbxConnOutSourcePort_Type()
)
cslbxConnOutSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnOutSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnOutSourcePort.setDescription("The source port of the load-balanced Extended Conn.")
_CslbxConnState_Type = SlbConnectionState
_CslbxConnState_Object = MibTableColumn
cslbxConnState = _CslbxConnState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 12, 1, 1, 15),
    _CslbxConnState_Type()
)
cslbxConnState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxConnState.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnState.setDescription("The current state of this Extended Conn.")
_CslbxNotifObjects_ObjectIdentity = ObjectIdentity
cslbxNotifObjects = _CslbxNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 13)
)


class _CslbxFtStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cslbxFtStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CslbxFtStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CslbxFtStateChangeNotifEnabled_Object = MibScalar
cslbxFtStateChangeNotifEnabled = _CslbxFtStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 13, 1),
    _CslbxFtStateChangeNotifEnabled_Type()
)
cslbxFtStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxFtStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFtStateChangeNotifEnabled.setDescription("This object controls the generation of cslbxFtStateChange notification. 'true' Indicates that cslbxFtStateChange notification is to be generated when the state changes. That is, notification generation is enabled. 'false' Indicates that cslbxFtStateChange notification generation is disabled.")
_CslbxOwnerObjects_ObjectIdentity = ObjectIdentity
cslbxOwnerObjects = _CslbxOwnerObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14)
)
_CslbxOwnerTable_Object = MibTable
cslbxOwnerTable = _CslbxOwnerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1)
)
if mibBuilder.loadTexts:
    cslbxOwnerTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerTable.setDescription("Table of Owners of the load balancing objects.")
_CslbxOwnerTableEntry_Object = MibTableRow
cslbxOwnerTableEntry = _CslbxOwnerTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1, 1)
)
cslbxOwnerTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxOwnerName"),
)
if mibBuilder.loadTexts:
    cslbxOwnerTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerTableEntry.setDescription("Information about a particular Owner configured on a particular local SLB entity.")
_CslbxOwnerName_Type = SlbObjectNameString
_CslbxOwnerName_Object = MibTableColumn
cslbxOwnerName = _CslbxOwnerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1, 1, 1),
    _CslbxOwnerName_Type()
)
cslbxOwnerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxOwnerName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerName.setDescription("The name of the owner of the configured SLB objects.")


class _CslbxOwnerContactInfo_Type(SnmpAdminString):
    """Custom type cslbxOwnerContactInfo based on SnmpAdminString"""
    defaultHexValue = ""


_CslbxOwnerContactInfo_Type.__name__ = "SnmpAdminString"
_CslbxOwnerContactInfo_Object = MibTableColumn
cslbxOwnerContactInfo = _CslbxOwnerContactInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1, 1, 2),
    _CslbxOwnerContactInfo_Type()
)
cslbxOwnerContactInfo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxOwnerContactInfo.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerContactInfo.setDescription("The contact information for this Owner.")


class _CslbxOwnerBillingInfo_Type(SnmpAdminString):
    """Custom type cslbxOwnerBillingInfo based on SnmpAdminString"""
    defaultHexValue = ""


_CslbxOwnerBillingInfo_Type.__name__ = "SnmpAdminString"
_CslbxOwnerBillingInfo_Object = MibTableColumn
cslbxOwnerBillingInfo = _CslbxOwnerBillingInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1, 1, 3),
    _CslbxOwnerBillingInfo_Type()
)
cslbxOwnerBillingInfo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxOwnerBillingInfo.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerBillingInfo.setDescription("The billing information for this Owner.")


class _CslbxOwnerMaxConns_Type(Unsigned32):
    """Custom type cslbxOwnerMaxConns based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CslbxOwnerMaxConns_Type.__name__ = "Unsigned32"
_CslbxOwnerMaxConns_Object = MibTableColumn
cslbxOwnerMaxConns = _CslbxOwnerMaxConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1, 1, 4),
    _CslbxOwnerMaxConns_Type()
)
cslbxOwnerMaxConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxOwnerMaxConns.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerMaxConns.setDescription("The maximum of connections can be opened to the virtual servers associated with this Owner. The value of zero indicates that there is no upper limit of connections associated with this Owner.")
_CslbxOwnerRowStatus_Type = RowStatus
_CslbxOwnerRowStatus_Object = MibTableColumn
cslbxOwnerRowStatus = _CslbxOwnerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 14, 1, 1, 5),
    _CslbxOwnerRowStatus_Type()
)
cslbxOwnerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxOwnerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxOwnerTable following the RowStatus textual convention.")
_CslbxScriptObjects_ObjectIdentity = ObjectIdentity
cslbxScriptObjects = _CslbxScriptObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15)
)
_CslbxScriptFileTable_Object = MibTable
cslbxScriptFileTable = _CslbxScriptFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 1)
)
if mibBuilder.loadTexts:
    cslbxScriptFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptFileTable.setDescription("Table of Script files to be downloaded into a particular SLB device. The content of these text files can be excuted by the SLB device to provide additional health check functionality.")
_CslbxScriptFileTableEntry_Object = MibTableRow
cslbxScriptFileTableEntry = _CslbxScriptFileTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 1, 1)
)
cslbxScriptFileTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxScriptFileIndex"),
)
if mibBuilder.loadTexts:
    cslbxScriptFileTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptFileTableEntry.setDescription("Information about a particular Script file configured on a particular local SLB entity.")


class _CslbxScriptFileIndex_Type(Unsigned32):
    """Custom type cslbxScriptFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CslbxScriptFileIndex_Type.__name__ = "Unsigned32"
_CslbxScriptFileIndex_Object = MibTableColumn
cslbxScriptFileIndex = _CslbxScriptFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 1, 1, 1),
    _CslbxScriptFileIndex_Type()
)
cslbxScriptFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxScriptFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptFileIndex.setDescription("The Script file index.")


class _CslbxScriptFileUrl_Type(SnmpAdminString):
    """Custom type cslbxScriptFileUrl based on SnmpAdminString"""
    defaultHexValue = ""


_CslbxScriptFileUrl_Type.__name__ = "SnmpAdminString"
_CslbxScriptFileUrl_Object = MibTableColumn
cslbxScriptFileUrl = _CslbxScriptFileUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 1, 1, 2),
    _CslbxScriptFileUrl_Type()
)
cslbxScriptFileUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxScriptFileUrl.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptFileUrl.setDescription("The name and location of the Script file.")
_CslbxScriptFileRowStatus_Type = RowStatus
_CslbxScriptFileRowStatus_Object = MibTableColumn
cslbxScriptFileRowStatus = _CslbxScriptFileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 1, 1, 3),
    _CslbxScriptFileRowStatus_Type()
)
cslbxScriptFileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxScriptFileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptFileRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxScriptFileTable following the RowStatus textual convention.")
_CslbxScriptTaskTable_Object = MibTable
cslbxScriptTaskTable = _CslbxScriptTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 2)
)
if mibBuilder.loadTexts:
    cslbxScriptTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptTaskTable.setDescription("Table of Script tasks to be executed by the SLB device when it is online. The scripts from the cslbxScriptFileTable are referenced in this table by the named labels.")
_CslbxScriptTaskTableEntry_Object = MibTableRow
cslbxScriptTaskTableEntry = _CslbxScriptTaskTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 2, 1)
)
cslbxScriptTaskTableEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-EXT-MIB", "cslbxScriptTaskIndex"),
)
if mibBuilder.loadTexts:
    cslbxScriptTaskTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptTaskTableEntry.setDescription("Information about a particular Script task configured on a particular local SLB entity.")


class _CslbxScriptTaskIndex_Type(Unsigned32):
    """Custom type cslbxScriptTaskIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CslbxScriptTaskIndex_Type.__name__ = "Unsigned32"
_CslbxScriptTaskIndex_Object = MibTableColumn
cslbxScriptTaskIndex = _CslbxScriptTaskIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 2, 1, 1),
    _CslbxScriptTaskIndex_Type()
)
cslbxScriptTaskIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxScriptTaskIndex.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptTaskIndex.setDescription("The Script task index.")


class _CslbxScriptTaskScriptName_Type(SlbFunctionNameString):
    """Custom type cslbxScriptTaskScriptName based on SlbFunctionNameString"""
    defaultHexValue = ""


_CslbxScriptTaskScriptName_Type.__name__ = "SlbFunctionNameString"
_CslbxScriptTaskScriptName_Object = MibTableColumn
cslbxScriptTaskScriptName = _CslbxScriptTaskScriptName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 2, 1, 2),
    _CslbxScriptTaskScriptName_Type()
)
cslbxScriptTaskScriptName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxScriptTaskScriptName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptTaskScriptName.setDescription("The name of the function to be executed.")


class _CslbxScriptTaskScriptArguments_Type(SnmpAdminString):
    """Custom type cslbxScriptTaskScriptArguments based on SnmpAdminString"""
    defaultHexValue = ""


_CslbxScriptTaskScriptArguments_Type.__name__ = "SnmpAdminString"
_CslbxScriptTaskScriptArguments_Object = MibTableColumn
cslbxScriptTaskScriptArguments = _CslbxScriptTaskScriptArguments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 2, 1, 3),
    _CslbxScriptTaskScriptArguments_Type()
)
cslbxScriptTaskScriptArguments.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxScriptTaskScriptArguments.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptTaskScriptArguments.setDescription("The argument parameters passed into the executable Script.")
_CslbxScriptTaskRowStatus_Type = RowStatus
_CslbxScriptTaskRowStatus_Object = MibTableColumn
cslbxScriptTaskRowStatus = _CslbxScriptTaskRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 15, 2, 1, 4),
    _CslbxScriptTaskRowStatus_Type()
)
cslbxScriptTaskRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxScriptTaskRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptTaskRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxScriptTaskTable following the RowStatus textual convention.")
_CiscoSlbExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoSlbExtMIBConform = _CiscoSlbExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2)
)
_CslbxMIBCompliances_ObjectIdentity = ObjectIdentity
cslbxMIBCompliances = _CslbxMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 1)
)
_CslbxMIBGroups_ObjectIdentity = ObjectIdentity
cslbxMIBGroups = _CslbxMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2)
)
slbStatsTableEntry.registerAugmentions(
    ("CISCO-SLB-EXT-MIB",
     "cslbxStatsTableEntry")
)
cslbxStatsTableEntry.setIndexNames(*slbStatsTableEntry.getIndexNames())
slbServerFarmTableEntry.registerAugmentions(
    ("CISCO-SLB-EXT-MIB",
     "cslbxServerFarmTableEntry")
)
cslbxServerFarmTableEntry.setIndexNames(*slbServerFarmTableEntry.getIndexNames())
slbServerFarmTableEntry.registerAugmentions(
    ("CISCO-SLB-EXT-MIB",
     "cslbxServerFarmStatsEntry")
)
cslbxServerFarmStatsEntry.setIndexNames(*slbServerFarmTableEntry.getIndexNames())
cslbxStickyGroupEntry.registerAugmentions(
    ("CISCO-SLB-EXT-MIB",
     "cslbxStickyGroupExtEntry")
)
cslbxStickyGroupExtEntry.setIndexNames(*cslbxStickyGroupEntry.getIndexNames())
slbVirtualServerTableEntry.registerAugmentions(
    ("CISCO-SLB-EXT-MIB",
     "cslbxVirtualServerTableEntry")
)
cslbxVirtualServerTableEntry.setIndexNames(*slbVirtualServerTableEntry.getIndexNames())

# Managed Objects groups

cslbxStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 1)
)
cslbxStatsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStatsServerInitConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsServerInitHCConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsCurrConnections"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsCurrServerInitConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsFailedConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsFailedServerInitConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsL4PolicyConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsL7PolicyConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsDroppedL4PolicyConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsDroppedL7PolicyConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsFtpConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsHttpRedirectConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsDroppedRedirectConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsNoMatchPolicyRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsNoCfgPolicyRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsNoActiveServerRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsAclDenyRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsMaxParseLenRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsBadSslFormatRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsL7ParserErrorRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsVerMismatchRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsOutOfMemoryRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsTimedOutConnections"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsTcpChecksumErrorPkts"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsIpChecksumErrorPkts"))
)
if mibBuilder.loadTexts:
    cslbxStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsGroup.setDescription("A collection of additional global statistics objects for the SLB entity.")

cslbxServerFarmsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 2)
)
cslbxServerFarmsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxServerFarmHashMaskAddrType"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmHashMaskAddr"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmClientNatPool"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmFailAction"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmHttpReturnCodeMap"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmInFailedThreshold"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmInbandResetTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrRelocationStr"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrBackupString"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrRedirectCode"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrRedirectPort"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrState"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrNumberOfConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrMaxConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrAdminWeight"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrOperWeight"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrMetric"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrTotalConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrHCTotalConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxRedirectSvrRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmProbeRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxServerFarmsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmsGroup.setDescription("A collection of cslbxServerFarmTable and cslbxRedirectSvrTable objects used to further define an SLB server farm.")

cslbxClientNatPoolsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 3)
)
cslbxClientNatPoolsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxNatPoolStartAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxNatPoolStartAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxNatPoolEndAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxNatPoolEndAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxNatPoolRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxClientNatPoolsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxClientNatPoolsGroup.setDescription("The SLB client NAT pool objects.")

cslbxStickyGroupsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 4)
)
cslbxStickyGroupsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStickyGroupType"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupMaskAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupMaskAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupCookieName"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupStickyTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxStickyGroupsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cslbxStickyGroupsGroup.setDescription("The SLB sticky group objects.")

cslbxStickyObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 5)
)
cslbxStickyObjectsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStickyObjectGroupId"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectType"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectSourceInfo"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectRealAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectRealAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectRealPort"))
)
if mibBuilder.loadTexts:
    cslbxStickyObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyObjectsGroup.setDescription("The SLB Extended sticky objects.")

cslbxMapsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 6)
)
cslbxMapsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxMapType"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionFieldName"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionValue"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeMaxValue"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeThreshold"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeResetTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeType"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxMapsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapsGroup.setDescription("The SLB map objects.")

cslbxPoliciesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 8)
)
cslbxPoliciesGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxPolicyClientGroupNumber"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyClientGroupName"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyUrlMap"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyCookieMap"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyGenericHeaderMap"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyDscpEnabled"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyDscpStamping"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyFarmName"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxPoliciesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxPoliciesGroup.setDescription("The SLB policy objects.")

cslbxVirtualServersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 9)
)
cslbxVirtualServersGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxVirtualAdvertiseOption"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualVlanId"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualReplicationMode"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualPendingTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualL7MaxParseLength"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualHttpPersistenceSlb"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualURLHashBeginString"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualURLHashEndString"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleCurrentConnections"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleTotalConnections"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleHCTotalConnections"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleTotalClientPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleHCTotalClientPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleTotalServerPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleHCTotalServerPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxVirtualServersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualServersGroup.setDescription("A collection of virtual server and rule objects used to further define layer 7 parameters for the SLB virtual server.")

cslbxVlansGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 10)
)
cslbxVlansGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxVlanType"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlanAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlanAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlanMaskAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlanMaskAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlanRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxAliasAddrRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxStaticRouteRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxVlansGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVlansGroup.setDescription("The SLB VLAN configuration objects.")

cslbxFaultToleranceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 11)
)
cslbxFaultToleranceGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxFtGroupId"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtVlanId"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtPreempt"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtPriority"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtHeartBeatTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtFailThreshold"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtState"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtStateChangeTime"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRxHeartBeatMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtTxHeartBeatMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRxUpdateMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtTxUpdateMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRxCoupMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtTxCoupMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRxElectMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtTxElectMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRxConnReplMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtTxConnReplMsgs"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRxPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtDropPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtDuplPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtXsumErrPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtBuffErrPackets"),
        ("CISCO-SLB-EXT-MIB", "cslbxFtRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxFaultToleranceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxFaultToleranceGroup.setDescription("The SLB Fault Tolerance objects.")

cslbxConnsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 12)
)
cslbxConnsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxConnInDestAddrType"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnInDestAddr"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnInDestPort"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnInSourceAddrType"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnInSourceAddr"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnInSourcePort"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnProtocol"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnOutDestAddrType"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnOutDestAddr"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnOutDestPort"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnOutSourceAddrType"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnOutSourceAddr"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnOutSourcePort"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnState"))
)
if mibBuilder.loadTexts:
    cslbxConnsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxConnsGroup.setDescription("The SLB Extended Conn objects.")

cslbxXmlConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 13)
)
cslbxXmlConfigGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxXmlConfigEnabled"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigVlanId"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigListeningPort"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxXmlConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlConfigGroup.setDescription("The SLB XML configuration objects.")

cslbxNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 14)
)
cslbxNotifControlGroup.setObjects(
    ("CISCO-SLB-EXT-MIB", "cslbxFtStateChangeNotifEnabled")
)
if mibBuilder.loadTexts:
    cslbxNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNotifControlGroup.setDescription("The collection of objects to control the notifications for state changed in a SLB device.")

cslbxXmlUserAccessGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 16)
)
cslbxXmlUserAccessGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxXmlConfigUserName"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigPassword"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigClientGroupNumber"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigClientGroupName"))
)
if mibBuilder.loadTexts:
    cslbxXmlUserAccessGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxXmlUserAccessGroup.setDescription("The collection of additional objects used to further control the access to the SLB XML management interface.")

cslbxOwnerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 17)
)
cslbxOwnerGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxVirtualOwnerName"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerContactInfo"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerBillingInfo"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerMaxConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxOwnerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxOwnerGroup.setDescription("The collection of objects used to define the Owner information of an SLB Virtual Server object.")

cslbxBackupServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 18)
)
cslbxBackupServerGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxPolicyBackupFarmName"),
        ("CISCO-SLB-EXT-MIB", "cslbxPolicyBkFarmStickyEnabled"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualBackupFarmName"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualBkFarmStickyEnabled"))
)
if mibBuilder.loadTexts:
    cslbxBackupServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxBackupServerGroup.setDescription("The collection of objects used to define the SLB Backup Server Farm option.")

cslbxScriptedProbeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 19)
)
cslbxScriptedProbeGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxScriptFileUrl"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptFileRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptTaskScriptName"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptTaskScriptArguments"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptTaskRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxScriptedProbeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxScriptedProbeGroup.setDescription("The collection of objects to configure executable Script in an SLB device.")

cslbxReverseStickyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 20)
)
cslbxReverseStickyGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxPolicyReverseStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualReverseStickyGroup"))
)
if mibBuilder.loadTexts:
    cslbxReverseStickyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxReverseStickyGroup.setDescription("The collection of objects used to configure the Reverse Sticky option.")

cslbxVirtualServersExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 22)
)
cslbxVirtualServersExtGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxVirtualMaxConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualFlowMode"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualSSLStickyOffset"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualSSLStickyLength"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleTotalClientOctets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleHCTotalClientOctets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleTotalServerOctets"),
        ("CISCO-SLB-EXT-MIB", "cslbxRuleHCTotalServerOctets"))
)
if mibBuilder.loadTexts:
    cslbxVirtualServersExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxVirtualServersExtGroup.setDescription("The collection of additional objects used to define SSL sticky option, packet counters and flow control for a SLB Virtual Server.")

cslbxMapsRev2Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 23)
)
cslbxMapsRev2Group.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxMapType"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionFieldName"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionValue"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpExpressionRequestMethod"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeMaxValue"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeThreshold"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeResetTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeType"),
        ("CISCO-SLB-EXT-MIB", "cslbxHttpReturnCodeRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxMapsRev2Group.setStatus("current")
if mibBuilder.loadTexts:
    cslbxMapsRev2Group.setDescription("The second revision of collection of objects used to define a SLB matching criteria.")

cslbxServerFarmsExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 24)
)
cslbxServerFarmsExtGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxServerFarmTransparent"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmSlowStart"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmHashHeaderName"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmHashCookieName"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmUrlPatternBegin"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmUrlPatternEnd"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmDescription"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmType"))
)
if mibBuilder.loadTexts:
    cslbxServerFarmsExtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cslbxServerFarmsExtGroup.setDescription("A collection of objects related to server farm.")

cslbxServerFarmsHttpRetCodeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 25)
)
cslbxServerFarmsHttpRetCodeGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeMaxValue"),
        ("CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeActionType"),
        ("CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeThreshold"),
        ("CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeResetTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeStorageType"),
        ("CISCO-SLB-EXT-MIB", "cslbxSfarmHttpRetCodeRowStatus"))
)
if mibBuilder.loadTexts:
    cslbxServerFarmsHttpRetCodeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmsHttpRetCodeGroup.setDescription("A collection of objects related to HTTP Return Codes in server farm.")

cslbxStickyGroupsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 26)
)
cslbxStickyGroupsGroupRev2.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStickyGroupType"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupMaskAddressType"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupMaskAddress"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupCookieName"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupStickyTimer"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupRowStatus"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupHeaderName"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupTimeoutActiveConn"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupReplicate"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyOffset"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyLength"))
)
if mibBuilder.loadTexts:
    cslbxStickyGroupsGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStickyGroupsGroupRev2.setDescription("The collection of objects for sticky features.")

cslbxCookieStickyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 27)
)
cslbxCookieStickyGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStickyCookieInsertEnable"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyCookieSecondary"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyCookieExpiryDate"))
)
if mibBuilder.loadTexts:
    cslbxCookieStickyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxCookieStickyGroup.setDescription("This group contains objects related to static Cookie.")

cslbxStatsHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 35)
)
cslbxStatsHCGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStatsL4PolicyHCConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsL7PolicyHCConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsDroppedL4PolicyHCConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsDroppedL7PolicyHCConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsNoMatchPolicyHCRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsNoCfgPolicyHCRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsAclDenyHCRejects"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsVerMismatchHCRejects"))
)
if mibBuilder.loadTexts:
    cslbxStatsHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxStatsHCGroup.setDescription("A collection of objects providing information specific to counter64 objects for SLB statistics.")

cslbxServerFarmStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 36)
)
cslbxServerFarmStatsGroup.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxServerFarmTotalConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmCurrConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmFailedConns"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmNumOfTimeFailOvers"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmNumOfTimeBkInServs"))
)
if mibBuilder.loadTexts:
    cslbxServerFarmStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmStatsGroup.setDescription("This group contains objects related to server farm statistics.")

cslbxServerFarmsExtGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 37)
)
cslbxServerFarmsExtGroupRev1.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxServerFarmTransparent"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmSlowStart"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmHashHeaderName"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmHashCookieName"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmUrlPatternBegin"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmUrlPatternEnd"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmDescription"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmType"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmState"))
)
if mibBuilder.loadTexts:
    cslbxServerFarmsExtGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cslbxServerFarmsExtGroupRev1.setDescription("A collection of objects related to server farm.")


# Notification objects

cslbxFtStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 0, 1)
)
cslbxFtStateChange.setObjects(
    ("CISCO-SLB-EXT-MIB", "cslbxFtState")
)
if mibBuilder.loadTexts:
    cslbxFtStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbxFtStateChange.setDescription("The notification generated when the Fault Tolerance process changes to a new state. The value of cslbxFtState indicates the new state.")


# Notifications groups

cslbxNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 2, 15)
)
cslbxNotifGroup.setObjects(
    ("CISCO-SLB-EXT-MIB", "cslbxFtStateChange")
)
if mibBuilder.loadTexts:
    cslbxNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbxNotifGroup.setDescription("The collection of notifications of CISCO-SLB-EXT-MIB entity that are required to support.")


# Agent capabilities


# Module compliance

cslbxMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 1, 1)
)
cslbxMIBCompliance.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStickyGroupsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxPoliciesGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxClientNatPoolsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlansGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxFaultToleranceGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifControlGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigGroup"))
)
if mibBuilder.loadTexts:
    cslbxMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cslbxMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SLB EXT MIB. The Content Switching Module (CSM) product supports this revision.")

cslbxMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 1, 2)
)
cslbxMIBComplianceRev1.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStickyGroupsGroupRev2"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxPoliciesGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxClientNatPoolsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlansGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxFaultToleranceGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifControlGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlUserAccessGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxBackupServerGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptedProbeGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxReverseStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersExtGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsRev2Group"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsExtGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxCookieStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsHttpRetCodeGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsHCGroup"))
)
if mibBuilder.loadTexts:
    cslbxMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cslbxMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco SLB EXT MIB. The Content Switching Module (CSM) product supports this revision.")

cslbxMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 1, 3)
)
cslbxMIBComplianceRev2.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStatsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupsGroupRev2"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxPoliciesGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxClientNatPoolsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlansGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxFaultToleranceGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifControlGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlUserAccessGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxBackupServerGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptedProbeGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxReverseStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersExtGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsRev2Group"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsExtGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxCookieStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsHttpRetCodeGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsHCGroup"))
)
if mibBuilder.loadTexts:
    cslbxMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cslbxMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco SLB EXT MIB.")

cslbxMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 2, 1, 4)
)
cslbxMIBComplianceRev3.setObjects(
      *(("CISCO-SLB-EXT-MIB", "cslbxStatsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyGroupsGroupRev2"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxPoliciesGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmStatsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxClientNatPoolsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVlansGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxFaultToleranceGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifControlGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxNotifGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxConnsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStickyObjectsGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlConfigGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxXmlUserAccessGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxOwnerGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxBackupServerGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxScriptedProbeGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxReverseStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxVirtualServersExtGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxMapsRev2Group"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsExtGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsExtGroupRev1"),
        ("CISCO-SLB-EXT-MIB", "cslbxCookieStickyGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxServerFarmsHttpRetCodeGroup"),
        ("CISCO-SLB-EXT-MIB", "cslbxStatsHCGroup"))
)
if mibBuilder.loadTexts:
    cslbxMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbxMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco SLB EXT MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SLB-EXT-MIB",
    **{"SlbObjectNameString": SlbObjectNameString,
       "SlbFunctionNameString": SlbFunctionNameString,
       "SlbUrlString": SlbUrlString,
       "SlbRegularExpression": SlbRegularExpression,
       "SlbFailAction": SlbFailAction,
       "SlbIpAdvertise": SlbIpAdvertise,
       "SlbStickyType": SlbStickyType,
       "SlbMapType": SlbMapType,
       "SlbReplicationMode": SlbReplicationMode,
       "SlbProbeAction": SlbProbeAction,
       "SlbVlanType": SlbVlanType,
       "SlbFtState": SlbFtState,
       "SlbDirectionalMode": SlbDirectionalMode,
       "ciscoSlbExtMIB": ciscoSlbExtMIB,
       "ciscoSlbExtMIBNotifs": ciscoSlbExtMIBNotifs,
       "cslbxFtStateChange": cslbxFtStateChange,
       "ciscoSlbExtMIBObjects": ciscoSlbExtMIBObjects,
       "cslbxStats": cslbxStats,
       "cslbxStatsTable": cslbxStatsTable,
       "cslbxStatsTableEntry": cslbxStatsTableEntry,
       "cslbxStatsServerInitConns": cslbxStatsServerInitConns,
       "cslbxStatsServerInitHCConns": cslbxStatsServerInitHCConns,
       "cslbxStatsCurrConnections": cslbxStatsCurrConnections,
       "cslbxStatsCurrServerInitConns": cslbxStatsCurrServerInitConns,
       "cslbxStatsFailedConns": cslbxStatsFailedConns,
       "cslbxStatsFailedServerInitConns": cslbxStatsFailedServerInitConns,
       "cslbxStatsL4PolicyConns": cslbxStatsL4PolicyConns,
       "cslbxStatsL7PolicyConns": cslbxStatsL7PolicyConns,
       "cslbxStatsDroppedL4PolicyConns": cslbxStatsDroppedL4PolicyConns,
       "cslbxStatsDroppedL7PolicyConns": cslbxStatsDroppedL7PolicyConns,
       "cslbxStatsFtpConns": cslbxStatsFtpConns,
       "cslbxStatsHttpRedirectConns": cslbxStatsHttpRedirectConns,
       "cslbxStatsDroppedRedirectConns": cslbxStatsDroppedRedirectConns,
       "cslbxStatsNoMatchPolicyRejects": cslbxStatsNoMatchPolicyRejects,
       "cslbxStatsNoCfgPolicyRejects": cslbxStatsNoCfgPolicyRejects,
       "cslbxStatsNoActiveServerRejects": cslbxStatsNoActiveServerRejects,
       "cslbxStatsAclDenyRejects": cslbxStatsAclDenyRejects,
       "cslbxStatsMaxParseLenRejects": cslbxStatsMaxParseLenRejects,
       "cslbxStatsBadSslFormatRejects": cslbxStatsBadSslFormatRejects,
       "cslbxStatsL7ParserErrorRejects": cslbxStatsL7ParserErrorRejects,
       "cslbxStatsVerMismatchRejects": cslbxStatsVerMismatchRejects,
       "cslbxStatsOutOfMemoryRejects": cslbxStatsOutOfMemoryRejects,
       "cslbxStatsTimedOutConnections": cslbxStatsTimedOutConnections,
       "cslbxStatsTcpChecksumErrorPkts": cslbxStatsTcpChecksumErrorPkts,
       "cslbxStatsIpChecksumErrorPkts": cslbxStatsIpChecksumErrorPkts,
       "cslbxStatsL4PolicyHCConns": cslbxStatsL4PolicyHCConns,
       "cslbxStatsL7PolicyHCConns": cslbxStatsL7PolicyHCConns,
       "cslbxStatsDroppedL4PolicyHCConns": cslbxStatsDroppedL4PolicyHCConns,
       "cslbxStatsDroppedL7PolicyHCConns": cslbxStatsDroppedL7PolicyHCConns,
       "cslbxStatsNoMatchPolicyHCRejects": cslbxStatsNoMatchPolicyHCRejects,
       "cslbxStatsNoCfgPolicyHCRejects": cslbxStatsNoCfgPolicyHCRejects,
       "cslbxStatsAclDenyHCRejects": cslbxStatsAclDenyHCRejects,
       "cslbxStatsVerMismatchHCRejects": cslbxStatsVerMismatchHCRejects,
       "cslbxServerFarms": cslbxServerFarms,
       "cslbxServerFarmTable": cslbxServerFarmTable,
       "cslbxServerFarmTableEntry": cslbxServerFarmTableEntry,
       "cslbxServerFarmHashMaskAddrType": cslbxServerFarmHashMaskAddrType,
       "cslbxServerFarmHashMaskAddr": cslbxServerFarmHashMaskAddr,
       "cslbxServerFarmClientNatPool": cslbxServerFarmClientNatPool,
       "cslbxServerFarmFailAction": cslbxServerFarmFailAction,
       "cslbxServerFarmHttpReturnCodeMap": cslbxServerFarmHttpReturnCodeMap,
       "cslbxServerFarmInFailedThreshold": cslbxServerFarmInFailedThreshold,
       "cslbxServerFarmInbandResetTimer": cslbxServerFarmInbandResetTimer,
       "cslbxServerFarmTransparent": cslbxServerFarmTransparent,
       "cslbxServerFarmSlowStart": cslbxServerFarmSlowStart,
       "cslbxServerFarmHashHeaderName": cslbxServerFarmHashHeaderName,
       "cslbxServerFarmHashCookieName": cslbxServerFarmHashCookieName,
       "cslbxServerFarmUrlPatternBegin": cslbxServerFarmUrlPatternBegin,
       "cslbxServerFarmUrlPatternEnd": cslbxServerFarmUrlPatternEnd,
       "cslbxServerFarmDescription": cslbxServerFarmDescription,
       "cslbxServerFarmType": cslbxServerFarmType,
       "cslbxServerFarmState": cslbxServerFarmState,
       "cslbxRedirectSvrTable": cslbxRedirectSvrTable,
       "cslbxRedirectSvrTableEntry": cslbxRedirectSvrTableEntry,
       "cslbxRedirectSvrFarmName": cslbxRedirectSvrFarmName,
       "cslbxRedirectSvrName": cslbxRedirectSvrName,
       "cslbxRedirectSvrRelocationStr": cslbxRedirectSvrRelocationStr,
       "cslbxRedirectSvrBackupString": cslbxRedirectSvrBackupString,
       "cslbxRedirectSvrRedirectCode": cslbxRedirectSvrRedirectCode,
       "cslbxRedirectSvrRedirectPort": cslbxRedirectSvrRedirectPort,
       "cslbxRedirectSvrState": cslbxRedirectSvrState,
       "cslbxRedirectSvrNumberOfConns": cslbxRedirectSvrNumberOfConns,
       "cslbxRedirectSvrMaxConns": cslbxRedirectSvrMaxConns,
       "cslbxRedirectSvrAdminWeight": cslbxRedirectSvrAdminWeight,
       "cslbxRedirectSvrOperWeight": cslbxRedirectSvrOperWeight,
       "cslbxRedirectSvrMetric": cslbxRedirectSvrMetric,
       "cslbxRedirectSvrTotalConns": cslbxRedirectSvrTotalConns,
       "cslbxRedirectSvrHCTotalConns": cslbxRedirectSvrHCTotalConns,
       "cslbxRedirectSvrRowStatus": cslbxRedirectSvrRowStatus,
       "cslbxServerFarmProbeTable": cslbxServerFarmProbeTable,
       "cslbxServerFarmProbeTableEntry": cslbxServerFarmProbeTableEntry,
       "cslbxServerFarmProbeFarmName": cslbxServerFarmProbeFarmName,
       "cslbxServerFarmProbeProbeName": cslbxServerFarmProbeProbeName,
       "cslbxServerFarmProbeRowStatus": cslbxServerFarmProbeRowStatus,
       "cslbxSfarmHttpReturnCodeTable": cslbxSfarmHttpReturnCodeTable,
       "cslbxSfarmHttpReturnCodeEntry": cslbxSfarmHttpReturnCodeEntry,
       "cslbxSfarmHttpRetCodeMinValue": cslbxSfarmHttpRetCodeMinValue,
       "cslbxSfarmHttpRetCodeMaxValue": cslbxSfarmHttpRetCodeMaxValue,
       "cslbxSfarmHttpRetCodeActionType": cslbxSfarmHttpRetCodeActionType,
       "cslbxSfarmHttpRetCodeThreshold": cslbxSfarmHttpRetCodeThreshold,
       "cslbxSfarmHttpRetCodeResetTimer": cslbxSfarmHttpRetCodeResetTimer,
       "cslbxSfarmHttpRetCodeStorageType": cslbxSfarmHttpRetCodeStorageType,
       "cslbxSfarmHttpRetCodeRowStatus": cslbxSfarmHttpRetCodeRowStatus,
       "cslbxServerFarmStatsTable": cslbxServerFarmStatsTable,
       "cslbxServerFarmStatsEntry": cslbxServerFarmStatsEntry,
       "cslbxServerFarmTotalConns": cslbxServerFarmTotalConns,
       "cslbxServerFarmCurrConns": cslbxServerFarmCurrConns,
       "cslbxServerFarmFailedConns": cslbxServerFarmFailedConns,
       "cslbxServerFarmNumOfTimeFailOvers": cslbxServerFarmNumOfTimeFailOvers,
       "cslbxServerFarmNumOfTimeBkInServs": cslbxServerFarmNumOfTimeBkInServs,
       "cslbxClientNatPools": cslbxClientNatPools,
       "cslbxNatPoolTable": cslbxNatPoolTable,
       "cslbxNatPoolEntry": cslbxNatPoolEntry,
       "cslbxNatPoolName": cslbxNatPoolName,
       "cslbxNatPoolStartAddressType": cslbxNatPoolStartAddressType,
       "cslbxNatPoolStartAddress": cslbxNatPoolStartAddress,
       "cslbxNatPoolEndAddressType": cslbxNatPoolEndAddressType,
       "cslbxNatPoolEndAddress": cslbxNatPoolEndAddress,
       "cslbxNatPoolRowStatus": cslbxNatPoolRowStatus,
       "cslbxStickyObjects": cslbxStickyObjects,
       "cslbxStickyGroupTable": cslbxStickyGroupTable,
       "cslbxStickyGroupEntry": cslbxStickyGroupEntry,
       "cslbxStickyGroupId": cslbxStickyGroupId,
       "cslbxStickyGroupType": cslbxStickyGroupType,
       "cslbxStickyGroupMaskAddressType": cslbxStickyGroupMaskAddressType,
       "cslbxStickyGroupMaskAddress": cslbxStickyGroupMaskAddress,
       "cslbxStickyGroupCookieName": cslbxStickyGroupCookieName,
       "cslbxStickyGroupStickyTimer": cslbxStickyGroupStickyTimer,
       "cslbxStickyGroupRowStatus": cslbxStickyGroupRowStatus,
       "cslbxStickyGroupHeaderName": cslbxStickyGroupHeaderName,
       "cslbxStickyGroupTimeoutActiveConn": cslbxStickyGroupTimeoutActiveConn,
       "cslbxStickyGroupReplicate": cslbxStickyGroupReplicate,
       "cslbxStickyObjectTable": cslbxStickyObjectTable,
       "cslbxStickyObjectTableEntry": cslbxStickyObjectTableEntry,
       "cslbxStickyObjectIndex": cslbxStickyObjectIndex,
       "cslbxStickyObjectGroupId": cslbxStickyObjectGroupId,
       "cslbxStickyObjectType": cslbxStickyObjectType,
       "cslbxStickyObjectSourceInfo": cslbxStickyObjectSourceInfo,
       "cslbxStickyObjectRealAddressType": cslbxStickyObjectRealAddressType,
       "cslbxStickyObjectRealAddress": cslbxStickyObjectRealAddress,
       "cslbxStickyObjectRealPort": cslbxStickyObjectRealPort,
       "cslbxStickyGroupExtTable": cslbxStickyGroupExtTable,
       "cslbxStickyGroupExtEntry": cslbxStickyGroupExtEntry,
       "cslbxStickyOffset": cslbxStickyOffset,
       "cslbxStickyLength": cslbxStickyLength,
       "cslbxStickyCookieSecondary": cslbxStickyCookieSecondary,
       "cslbxStickyCookieInsertEnable": cslbxStickyCookieInsertEnable,
       "cslbxStickyCookieExpiryDate": cslbxStickyCookieExpiryDate,
       "cslbxMaps": cslbxMaps,
       "cslbxMapTable": cslbxMapTable,
       "cslbxMapTableEntry": cslbxMapTableEntry,
       "cslbxMapName": cslbxMapName,
       "cslbxMapType": cslbxMapType,
       "cslbxMapRowStatus": cslbxMapRowStatus,
       "cslbxHttpExpressionTable": cslbxHttpExpressionTable,
       "cslbxHttpExpressionTableEntry": cslbxHttpExpressionTableEntry,
       "cslbxHttpExpressionMapName": cslbxHttpExpressionMapName,
       "cslbxHttpExpressionIndex": cslbxHttpExpressionIndex,
       "cslbxHttpExpressionFieldName": cslbxHttpExpressionFieldName,
       "cslbxHttpExpressionValue": cslbxHttpExpressionValue,
       "cslbxHttpExpressionRowStatus": cslbxHttpExpressionRowStatus,
       "cslbxHttpExpressionRequestMethod": cslbxHttpExpressionRequestMethod,
       "cslbxHttpReturnCodeTable": cslbxHttpReturnCodeTable,
       "cslbxHttpReturnCodeEntry": cslbxHttpReturnCodeEntry,
       "cslbxHttpReturnCodeMapName": cslbxHttpReturnCodeMapName,
       "cslbxHttpReturnCodeMinValue": cslbxHttpReturnCodeMinValue,
       "cslbxHttpReturnCodeMaxValue": cslbxHttpReturnCodeMaxValue,
       "cslbxHttpReturnCodeThreshold": cslbxHttpReturnCodeThreshold,
       "cslbxHttpReturnCodeResetTimer": cslbxHttpReturnCodeResetTimer,
       "cslbxHttpReturnCodeType": cslbxHttpReturnCodeType,
       "cslbxHttpReturnCodeRowStatus": cslbxHttpReturnCodeRowStatus,
       "cslbxServerProbes": cslbxServerProbes,
       "cslbxPolicies": cslbxPolicies,
       "cslbxPolicyTable": cslbxPolicyTable,
       "cslbxPolicyTableEntry": cslbxPolicyTableEntry,
       "cslbxPolicyName": cslbxPolicyName,
       "cslbxPolicyClientGroupNumber": cslbxPolicyClientGroupNumber,
       "cslbxPolicyClientGroupName": cslbxPolicyClientGroupName,
       "cslbxPolicyUrlMap": cslbxPolicyUrlMap,
       "cslbxPolicyCookieMap": cslbxPolicyCookieMap,
       "cslbxPolicyGenericHeaderMap": cslbxPolicyGenericHeaderMap,
       "cslbxPolicyStickyGroup": cslbxPolicyStickyGroup,
       "cslbxPolicyDscpEnabled": cslbxPolicyDscpEnabled,
       "cslbxPolicyDscpStamping": cslbxPolicyDscpStamping,
       "cslbxPolicyFarmName": cslbxPolicyFarmName,
       "cslbxPolicyRowStatus": cslbxPolicyRowStatus,
       "cslbxPolicyBackupFarmName": cslbxPolicyBackupFarmName,
       "cslbxPolicyBkFarmStickyEnabled": cslbxPolicyBkFarmStickyEnabled,
       "cslbxPolicyReverseStickyGroup": cslbxPolicyReverseStickyGroup,
       "cslbxVirtualServers": cslbxVirtualServers,
       "cslbxVirtualServerTable": cslbxVirtualServerTable,
       "cslbxVirtualServerTableEntry": cslbxVirtualServerTableEntry,
       "cslbxVirtualAdvertiseOption": cslbxVirtualAdvertiseOption,
       "cslbxVirtualVlanId": cslbxVirtualVlanId,
       "cslbxVirtualReplicationMode": cslbxVirtualReplicationMode,
       "cslbxVirtualPendingTimer": cslbxVirtualPendingTimer,
       "cslbxVirtualL7MaxParseLength": cslbxVirtualL7MaxParseLength,
       "cslbxVirtualHttpPersistenceSlb": cslbxVirtualHttpPersistenceSlb,
       "cslbxVirtualURLHashBeginString": cslbxVirtualURLHashBeginString,
       "cslbxVirtualURLHashEndString": cslbxVirtualURLHashEndString,
       "cslbxVirtualMaxConns": cslbxVirtualMaxConns,
       "cslbxVirtualOwnerName": cslbxVirtualOwnerName,
       "cslbxVirtualFlowMode": cslbxVirtualFlowMode,
       "cslbxVirtualSSLStickyOffset": cslbxVirtualSSLStickyOffset,
       "cslbxVirtualSSLStickyLength": cslbxVirtualSSLStickyLength,
       "cslbxVirtualReverseStickyGroup": cslbxVirtualReverseStickyGroup,
       "cslbxVirtualBackupFarmName": cslbxVirtualBackupFarmName,
       "cslbxVirtualBkFarmStickyEnabled": cslbxVirtualBkFarmStickyEnabled,
       "cslbxRuleTable": cslbxRuleTable,
       "cslbxRuleEntry": cslbxRuleEntry,
       "cslbxRuleVirtualServerName": cslbxRuleVirtualServerName,
       "cslbxRulePolicyName": cslbxRulePolicyName,
       "cslbxRuleCurrentConnections": cslbxRuleCurrentConnections,
       "cslbxRuleTotalConnections": cslbxRuleTotalConnections,
       "cslbxRuleHCTotalConnections": cslbxRuleHCTotalConnections,
       "cslbxRuleTotalClientPackets": cslbxRuleTotalClientPackets,
       "cslbxRuleHCTotalClientPackets": cslbxRuleHCTotalClientPackets,
       "cslbxRuleTotalServerPackets": cslbxRuleTotalServerPackets,
       "cslbxRuleHCTotalServerPackets": cslbxRuleHCTotalServerPackets,
       "cslbxRuleRowStatus": cslbxRuleRowStatus,
       "cslbxRuleTotalClientOctets": cslbxRuleTotalClientOctets,
       "cslbxRuleHCTotalClientOctets": cslbxRuleHCTotalClientOctets,
       "cslbxRuleTotalServerOctets": cslbxRuleTotalServerOctets,
       "cslbxRuleHCTotalServerOctets": cslbxRuleHCTotalServerOctets,
       "cslbxVlans": cslbxVlans,
       "cslbxVlanTable": cslbxVlanTable,
       "cslbxVlanEntry": cslbxVlanEntry,
       "cslbxVlanId": cslbxVlanId,
       "cslbxVlanType": cslbxVlanType,
       "cslbxVlanAddressType": cslbxVlanAddressType,
       "cslbxVlanAddress": cslbxVlanAddress,
       "cslbxVlanMaskAddressType": cslbxVlanMaskAddressType,
       "cslbxVlanMaskAddress": cslbxVlanMaskAddress,
       "cslbxVlanRowStatus": cslbxVlanRowStatus,
       "cslbxAliasAddrTable": cslbxAliasAddrTable,
       "cslbxAliasAddrEntry": cslbxAliasAddrEntry,
       "cslbxAliasAddrVlanId": cslbxAliasAddrVlanId,
       "cslbxAliasAddrAddressType": cslbxAliasAddrAddressType,
       "cslbxAliasAddrAddress": cslbxAliasAddrAddress,
       "cslbxAliasAddrRowStatus": cslbxAliasAddrRowStatus,
       "cslbxStaticRouteTable": cslbxStaticRouteTable,
       "cslbxStaticRouteEntry": cslbxStaticRouteEntry,
       "cslbxStaticRouteVlanId": cslbxStaticRouteVlanId,
       "cslbxStaticRouteSubnetAddrType": cslbxStaticRouteSubnetAddrType,
       "cslbxStaticRouteSubnetAddr": cslbxStaticRouteSubnetAddr,
       "cslbxStaticRouteMaskAddrType": cslbxStaticRouteMaskAddrType,
       "cslbxStaticRouteMaskAddr": cslbxStaticRouteMaskAddr,
       "cslbxStaticRouteGatewayAddrType": cslbxStaticRouteGatewayAddrType,
       "cslbxStaticRouteGatewayAddr": cslbxStaticRouteGatewayAddr,
       "cslbxStaticRouteRowStatus": cslbxStaticRouteRowStatus,
       "cslbxFaultTolerance": cslbxFaultTolerance,
       "cslbxFtTable": cslbxFtTable,
       "cslbxFtTableEntry": cslbxFtTableEntry,
       "cslbxFtGroupId": cslbxFtGroupId,
       "cslbxFtVlanId": cslbxFtVlanId,
       "cslbxFtPreempt": cslbxFtPreempt,
       "cslbxFtPriority": cslbxFtPriority,
       "cslbxFtHeartBeatTimer": cslbxFtHeartBeatTimer,
       "cslbxFtFailThreshold": cslbxFtFailThreshold,
       "cslbxFtState": cslbxFtState,
       "cslbxFtStateChangeTime": cslbxFtStateChangeTime,
       "cslbxFtRxHeartBeatMsgs": cslbxFtRxHeartBeatMsgs,
       "cslbxFtTxHeartBeatMsgs": cslbxFtTxHeartBeatMsgs,
       "cslbxFtRxUpdateMsgs": cslbxFtRxUpdateMsgs,
       "cslbxFtTxUpdateMsgs": cslbxFtTxUpdateMsgs,
       "cslbxFtRxCoupMsgs": cslbxFtRxCoupMsgs,
       "cslbxFtTxCoupMsgs": cslbxFtTxCoupMsgs,
       "cslbxFtRxElectMsgs": cslbxFtRxElectMsgs,
       "cslbxFtTxElectMsgs": cslbxFtTxElectMsgs,
       "cslbxFtRxConnReplMsgs": cslbxFtRxConnReplMsgs,
       "cslbxFtTxConnReplMsgs": cslbxFtTxConnReplMsgs,
       "cslbxFtRxPackets": cslbxFtRxPackets,
       "cslbxFtDropPackets": cslbxFtDropPackets,
       "cslbxFtDuplPackets": cslbxFtDuplPackets,
       "cslbxFtXsumErrPackets": cslbxFtXsumErrPackets,
       "cslbxFtBuffErrPackets": cslbxFtBuffErrPackets,
       "cslbxFtRowStatus": cslbxFtRowStatus,
       "cslbxXmlConfig": cslbxXmlConfig,
       "cslbxXmlConfigTable": cslbxXmlConfigTable,
       "cslbxXmlConfigTableEntry": cslbxXmlConfigTableEntry,
       "cslbxXmlConfigEnabled": cslbxXmlConfigEnabled,
       "cslbxXmlConfigVlanId": cslbxXmlConfigVlanId,
       "cslbxXmlConfigListeningPort": cslbxXmlConfigListeningPort,
       "cslbxXmlConfigRowStatus": cslbxXmlConfigRowStatus,
       "cslbxXmlConfigUserName": cslbxXmlConfigUserName,
       "cslbxXmlConfigPassword": cslbxXmlConfigPassword,
       "cslbxXmlConfigClientGroupNumber": cslbxXmlConfigClientGroupNumber,
       "cslbxXmlConfigClientGroupName": cslbxXmlConfigClientGroupName,
       "cslbxConnections": cslbxConnections,
       "cslbxConnTable": cslbxConnTable,
       "cslbxConnTableEntry": cslbxConnTableEntry,
       "cslbxConnIndex": cslbxConnIndex,
       "cslbxConnInDestAddrType": cslbxConnInDestAddrType,
       "cslbxConnInDestAddr": cslbxConnInDestAddr,
       "cslbxConnInDestPort": cslbxConnInDestPort,
       "cslbxConnInSourceAddrType": cslbxConnInSourceAddrType,
       "cslbxConnInSourceAddr": cslbxConnInSourceAddr,
       "cslbxConnInSourcePort": cslbxConnInSourcePort,
       "cslbxConnProtocol": cslbxConnProtocol,
       "cslbxConnOutDestAddrType": cslbxConnOutDestAddrType,
       "cslbxConnOutDestAddr": cslbxConnOutDestAddr,
       "cslbxConnOutDestPort": cslbxConnOutDestPort,
       "cslbxConnOutSourceAddrType": cslbxConnOutSourceAddrType,
       "cslbxConnOutSourceAddr": cslbxConnOutSourceAddr,
       "cslbxConnOutSourcePort": cslbxConnOutSourcePort,
       "cslbxConnState": cslbxConnState,
       "cslbxNotifObjects": cslbxNotifObjects,
       "cslbxFtStateChangeNotifEnabled": cslbxFtStateChangeNotifEnabled,
       "cslbxOwnerObjects": cslbxOwnerObjects,
       "cslbxOwnerTable": cslbxOwnerTable,
       "cslbxOwnerTableEntry": cslbxOwnerTableEntry,
       "cslbxOwnerName": cslbxOwnerName,
       "cslbxOwnerContactInfo": cslbxOwnerContactInfo,
       "cslbxOwnerBillingInfo": cslbxOwnerBillingInfo,
       "cslbxOwnerMaxConns": cslbxOwnerMaxConns,
       "cslbxOwnerRowStatus": cslbxOwnerRowStatus,
       "cslbxScriptObjects": cslbxScriptObjects,
       "cslbxScriptFileTable": cslbxScriptFileTable,
       "cslbxScriptFileTableEntry": cslbxScriptFileTableEntry,
       "cslbxScriptFileIndex": cslbxScriptFileIndex,
       "cslbxScriptFileUrl": cslbxScriptFileUrl,
       "cslbxScriptFileRowStatus": cslbxScriptFileRowStatus,
       "cslbxScriptTaskTable": cslbxScriptTaskTable,
       "cslbxScriptTaskTableEntry": cslbxScriptTaskTableEntry,
       "cslbxScriptTaskIndex": cslbxScriptTaskIndex,
       "cslbxScriptTaskScriptName": cslbxScriptTaskScriptName,
       "cslbxScriptTaskScriptArguments": cslbxScriptTaskScriptArguments,
       "cslbxScriptTaskRowStatus": cslbxScriptTaskRowStatus,
       "ciscoSlbExtMIBConform": ciscoSlbExtMIBConform,
       "cslbxMIBCompliances": cslbxMIBCompliances,
       "cslbxMIBCompliance": cslbxMIBCompliance,
       "cslbxMIBComplianceRev1": cslbxMIBComplianceRev1,
       "cslbxMIBComplianceRev2": cslbxMIBComplianceRev2,
       "cslbxMIBComplianceRev3": cslbxMIBComplianceRev3,
       "cslbxMIBGroups": cslbxMIBGroups,
       "cslbxStatsGroup": cslbxStatsGroup,
       "cslbxServerFarmsGroup": cslbxServerFarmsGroup,
       "cslbxClientNatPoolsGroup": cslbxClientNatPoolsGroup,
       "cslbxStickyGroupsGroup": cslbxStickyGroupsGroup,
       "cslbxStickyObjectsGroup": cslbxStickyObjectsGroup,
       "cslbxMapsGroup": cslbxMapsGroup,
       "cslbxPoliciesGroup": cslbxPoliciesGroup,
       "cslbxVirtualServersGroup": cslbxVirtualServersGroup,
       "cslbxVlansGroup": cslbxVlansGroup,
       "cslbxFaultToleranceGroup": cslbxFaultToleranceGroup,
       "cslbxConnsGroup": cslbxConnsGroup,
       "cslbxXmlConfigGroup": cslbxXmlConfigGroup,
       "cslbxNotifControlGroup": cslbxNotifControlGroup,
       "cslbxNotifGroup": cslbxNotifGroup,
       "cslbxXmlUserAccessGroup": cslbxXmlUserAccessGroup,
       "cslbxOwnerGroup": cslbxOwnerGroup,
       "cslbxBackupServerGroup": cslbxBackupServerGroup,
       "cslbxScriptedProbeGroup": cslbxScriptedProbeGroup,
       "cslbxReverseStickyGroup": cslbxReverseStickyGroup,
       "cslbxVirtualServersExtGroup": cslbxVirtualServersExtGroup,
       "cslbxMapsRev2Group": cslbxMapsRev2Group,
       "cslbxServerFarmsExtGroup": cslbxServerFarmsExtGroup,
       "cslbxServerFarmsHttpRetCodeGroup": cslbxServerFarmsHttpRetCodeGroup,
       "cslbxStickyGroupsGroupRev2": cslbxStickyGroupsGroupRev2,
       "cslbxCookieStickyGroup": cslbxCookieStickyGroup,
       "cslbxStatsHCGroup": cslbxStatsHCGroup,
       "cslbxServerFarmStatsGroup": cslbxServerFarmStatsGroup,
       "cslbxServerFarmsExtGroupRev1": cslbxServerFarmsExtGroupRev1}
)
