# SNMP MIB module (CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:15 2026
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

(SyslogSeverity,) = mibBuilder.importSymbols(
    "CISCO-SYSLOG-MIB",
    "SyslogSeverity")

(CiscoPort,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoTelepresenceExchangeSystemMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758)
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIB.setRevisions(
        ("2011-01-13 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIB.setLastUpdated("201101130000Z")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-txbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIB.setDescription("The main purpose of this MIB is to provide product component level configuration, status, statistics, events, and alarm notifications for the Cisco TelePresence Exchange System (CTX System). A network management entity can use this MIB to: - Discover cluster nodes - Discover resources and their configurations - Monitor status of all cluster nodes - Monitor status of resources - Monitor configuration status - Monitor license status - Monitor backup process status - Monitor scheduling allocation failures and port usage statistics - Monitor product level error events - Receive real time notifications for status change and error ********************************* System Overview ********************************* Cisco TelePresence Exchange System (CTX System) is a turnkey solution tailored to service providers who want to offer premium video collaboration services and TelePresence as a service to enterprise customers. The CTX System solution preserves the full TelePresence experience across enterprise and service provider boundaries, integrates with third party SD/HD video technology, and maximizes service and network value via tight integration with other Cisco video and unified collaboration products. The Cisco TelePresence Exchange is comprised of a variety of components in order to deliver a highly integrated video service platform that will meet the needs of the service provider. At the heart of the exchange is what we refer to as the core components that are standards based platforms containing custom software to deliver the majority of the systems services and functions. These core components are the Cisco TelePresence Exchange System. ********************************* System Components ********************************* The core components are broken down into three application functional areas; administration, call processing, and persistent data storage. Each application is run on a dedicated server. Each dedicated server has a backup server. For each CTX System there are six servers. The collection of servers are considered a cluster and the servers are considered nodes within the cluster. The below diagram illustrates the CTX System: Cisco TelePresence Exchange System (CTX System) /--------------------------------------------\\ | --------------- --------------- | | | Admin 1 | <----> | Admin 2 | | | --------------- --------------- | | | | | | --------------- --------------- | | | Call Engine 1 | <----> | Call Engine 2 | | | --------------- --------------- | | | | | | --------------- --------------- | | | Database 1 | <----> | Database 2 | | | --------------- --------------- | \\--------------------------------------------/ The overall system requires a number of other Cisco platforms to deliver an end-to-end solution. These other platforms are configured in the CTX System as resources. ********************************* Implementation ********************************* The administration servers provide management interfaces for the CTX System cluster nodes and for the resources configured. This MIB consolidates the configuration, status, alarms, errors, and statistics for all cluster nodes. Therefore this MIB will only be implemented on the admin servers. Each admin server can be polled independently or via a virtual IP address. Each admin server functions in an active/active mode with the same set of information. Hardware and operating system level information, such as CPU, memory, power supplies, fans, etc. remain accessible in hardware and operating system specific MIBS, such as HOST-RESOURCES-MIB, IF-MIB, ... ********************************* Configuration Tables and Linking ********************************* Configuration table hierarchal structure is as follows: ___ |- Cluster Nodes - CTX System devices | |- Service Providers - Logical grouping |-- Regions - Logical grouping | | | |--- Resources - General configs for resources | | that are common to all resources | | | |--- SIP Configs - SIP configurations such as | | SIP IP, port, and protocol | | | |--- Meeting Configs - Meeting configurations | | such as Min/Max meeting ID's | | | |--- Capacity Configs - Media port counts, | | large meeting support, etc. | |-- Organizations All configuration table entries have a globally unique key. No two keys will be the same within or across configuration tables. The intent is to allow network management applications to use these unique keys to link or join associated tables together. Configuration tables that have an association to another table will contain a key reference object. Multiple associations may exist, so the key reference will contain a number in the object name. This number indicates only that there are multiple associations. The reference key object name will have the appended syntax 'KeyRef1'. Optionally there maybe 'KeyRef2', etc. when multiple associations exist. Example of linking associated tables: REGION TABLE Entry: ctxRegionKey.1 = STRING: 8a960c882aa5cd64012aa5d3963b0028 ctxRegionName.1 = STRING: San Francisco ctxRegionDescr.1 = STRING: null ctxRegionServiceProviderKeyRef1.1 = STRING: 8a960c882aa5cd64012aa5d144730017 RESOURCE TABLE Entry: ctxResourceKey.1 = STRING: 8a960c882aca4db8012aca9bbdb401dd ctxResourceName.1 = STRING: abc-cuvcm ctxResourceDescr.1 = STRING: abc-cuvcm ctxResourceMgmtIPType.1 = INTEGER: ipv4(1) ctxResourceMgmtIPAddr.1 = STRING: 0.0.0.0 ctxResourceDeviceType.1 = INTEGER: cuvcm(9) ctxResourceRegionKeyRef1.1 = STRING: 8a960c882aa5cd64012aa5d3963b0028 For the above entry we can see that there is a ctxResourceRegionKeyRef1 that has the ctxRegionKey value for region 'San Francisco' . Therefore resource 'abc-cuvcm' is associated to region 'San Francisco' ********************************* Glossary ********************************* CTX System : Cisco TelePresence Exchange System Service Provider : A service provider is configured in the CTX System and serves as a logical grouping of configuration objects. Region : A region is defined as a set of 'like' resources in terms of network latency, jitter, quality of service, etc. Normally a region is a geographic area such as Americas, Europe, or Asia Pacific, but a region can be a smaller set of like resources such as East and West regions. Resource : A resource is server or network device that the CTX System includes in configuration to provide call signaling, media services, scheduling, or other function. Cluster Node: A cluster node is a server within the CTX System, such as admin server, call engine server, or database server. SIP Protocol: SIP protocol is the transport protocol used to exchange messages between user agents. The protocols are described in RFC3261. Port : Port is the media session port allocation, also referred to as screen E.164 : E.164 is an ITU-T recommendation for telephone numbers. Reference link http://www.itu.int/rec/T-REC-E.164/en Endpoint: End system TelePresence device CUCM : Cisco Unified Communications Manager SBC : Session Border Controller such as ASR-1000 CUBE(sp) CTMS : Cisco TelePresence Multipoint Switch CTS : Cisco TelePresence System endpoint CTS-MAN : Cisco TelePresence Manager CUVCM : Cisco Unified Videoconferencing Manager Media2 : Tandberg MSE 8510 blade TPS : Tandberg MSE 8710 blade VCS : Tandberg Video Communication Server TMS : Tandberg Management Suite XMLRPC : XML Remote Procedure Call protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



class CtxKeyId(TextualConvention, OctetString):
    status = "current"
    displayHint = "4x-"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "A key id is a globally unique key across all database tables and entries. This key will persist upon restart and reboot. This key is generated by the CTX System when the entry is added to the database. The format of the key is a HEX string value. The value can be up to 32 hexadecimal characters."


class CtxIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "An arbitrary (system-assigned) index for each instance. If MIB index persistence is configured via the CTX System CLI interface, this index will persist upon restart and reboot. When an entry is removed, this index will be cleared but will not be reused unless MIB index persistence is disabled or if persistence cache is cleared via the CTX System CLI interface."


class CtxPorts(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A port is the media session port allocation for a resource. It is commonly referred to as a media video RTP stream for a multipoint switch and an audio RTP steam for ISDN/IVR. It is also known as a segment or screen. A Cisco TelePresence System 1000 uses one port while a Cisco TelePresence System 3000 uses 3 ports, one for each video screen."


class CtxClusterNodeTypes(TextualConvention, Integer32):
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
        *(("admin", 1),
          ("engine", 2),
          ("db", 3))
    )

    if mibBuilder.loadTexts:
        description = "The types of cluster nodes. admin(1) - CTX System administrative server engine(2) - CTX System call processing engine server db(3) - CTX System database server"


class CtxHealthStates(TextualConvention, Integer32):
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
        *(("normal", 1),
          ("warning", 2),
          ("error", 3))
    )

    if mibBuilder.loadTexts:
        description = "The CTX System high level status. normal(1) - Normal operational state warning(2) - The system is in a warning state. A warning state needs attention, but is not affecting the system or solution from functioning. A warning state could be generated a redundant server is down or if a configured resource is down but is not affecting current call processing. error(3) - Error state indicates that the system is not fully usable and that immediate attention is required. Example of a error state is if both call engine servers are down."


class CtxResourceOperState(TextualConvention, Integer32):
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
        *(("operational", 1),
          ("disabled", 2),
          ("failed", 3),
          ("maintenance", 4),
          ("pending", 5),
          ("standby", 6),
          ("unreachable", 7))
    )

    if mibBuilder.loadTexts:
        description = "The resource operational state. The operational state of a resource is determined by the CTX system configuration and proactive health probe monitoring of the resource. An example of a health check probe is a SIP Options Ping or XMLRPC ping. operational(1) - Resource is fully operational and is successfully passing health probe validation checks. disabled(2) - Resource has been administratively disabled. failed(3) - Resource has failed to respond to consecutive health check probes or has failed due to an application failure on the resource. IP connectivity failures are indicated by the unreachable state. maintenance(4) - Resource is currently in maintenance mode. In this state, the resource may be up or down. Probe monitoring is not active on a device in this state. pending(5) - Resource is currently pending a state transition. When a device is added and fully configured, the device will be put into pending state till the health check probes have successfully passed. When passed the state will change to either operational or failed. A device that is put into maintenance mode will go into pending state till all calls are cleared from that device. standby(6) - A resource device in this state is considered fully operational, but is currently the standby server/resource. unreachable(7) - A resource will be in this state if the IP connectivity to the device is not functioning."


class CtxSIPProtocolType(TextualConvention, Integer32):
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
        *(("tcp", 1),
          ("udp", 2),
          ("tls", 3))
    )

    if mibBuilder.loadTexts:
        description = "The SIP transport protocol in use. tcp(1) - connection oriented transport udp(2) - connectionless transport tls(3) - Secured connection oriented transport"


class CtxResourceType(TextualConvention, Integer32):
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("ctms", 1),
          ("ivr", 2),
          ("sbc", 3),
          ("sip", 4),
          ("ctsmanager", 5),
          ("mseTps", 6),
          ("mseMedia2", 7),
          ("isdn", 8),
          ("cuvcm", 9),
          ("cucm", 10),
          ("vcs", 11),
          ("tms", 12))
    )

    if mibBuilder.loadTexts:
        description = "The resource device object type. ctms(1) - Cisco TelePresence Multipoint Switch ivr(2) - Interactive Voice Response sbc(3) - Session Border Controller sip(4) - Generic SIP user agent ctsmanager(5) - CTS Manager mseTps(6) - Tandberg MSE 8710 blade mseMedia2(7) - Tandberg MSG 8510 blade isdn(8) - ISDN PSTN gateway cuvcm(9) - Cisco Unified Videoconferencing Manager cucm(10) - Cisco Unified Communications Manager vcs(11) - Tandberg Video Communication Server tms(12) - Tandberg Management Suite server"


# MIB Managed Objects in the order of their OIDs

_CiscoTelepresenceExchangeSystemMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTelepresenceExchangeSystemMIBNotifs = _CiscoTelepresenceExchangeSystemMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0)
)
_CiscoTelepresenceExchangeSystemMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTelepresenceExchangeSystemMIBObjects = _CiscoTelepresenceExchangeSystemMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1)
)
_CtxConfigObjects_ObjectIdentity = ObjectIdentity
ctxConfigObjects = _CtxConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1)
)
_CtxServiceProviderTable_Object = MibTable
ctxServiceProviderTable = _CtxServiceProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ctxServiceProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderTable.setDescription("This table specifies the configuration information for service providers as they are configured in the CTX System. Service provider entries provide a logical grouping of regions, organizations, and resources.")
_CtxServiceProviderEntry_Object = MibTableRow
ctxServiceProviderEntry = _CtxServiceProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1, 1)
)
ctxServiceProviderEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxServiceProviderIndex"),
)
if mibBuilder.loadTexts:
    ctxServiceProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderEntry.setDescription("Each entry describes a service provider entry as configured in the CTX System.")
_CtxServiceProviderIndex_Type = CtxIndex
_CtxServiceProviderIndex_Object = MibTableColumn
ctxServiceProviderIndex = _CtxServiceProviderIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1, 1, 1),
    _CtxServiceProviderIndex_Type()
)
ctxServiceProviderIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxServiceProviderIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderIndex.setDescription("Service provider snmp instance configuration index.")
_CtxServiceProviderKey_Type = CtxKeyId
_CtxServiceProviderKey_Object = MibTableColumn
ctxServiceProviderKey = _CtxServiceProviderKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1, 1, 2),
    _CtxServiceProviderKey_Type()
)
ctxServiceProviderKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxServiceProviderKey.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderKey.setDescription("This object specifies the service provider ID key.")


class _CtxServiceProviderName_Type(DisplayString):
    """Custom type ctxServiceProviderName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtxServiceProviderName_Type.__name__ = "DisplayString"
_CtxServiceProviderName_Object = MibTableColumn
ctxServiceProviderName = _CtxServiceProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1, 1, 3),
    _CtxServiceProviderName_Type()
)
ctxServiceProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxServiceProviderName.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderName.setDescription("This object specifies the service provider name as configured in the CTX System.")


class _CtxServiceProviderDescr_Type(OctetString):
    """Custom type ctxServiceProviderDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtxServiceProviderDescr_Type.__name__ = "OctetString"
_CtxServiceProviderDescr_Object = MibTableColumn
ctxServiceProviderDescr = _CtxServiceProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1, 1, 4),
    _CtxServiceProviderDescr_Type()
)
ctxServiceProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxServiceProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderDescr.setDescription("This object specifies the service provider description as configured in the CTX System.")
_CtxServiceProviderHDNumber_Type = DisplayString
_CtxServiceProviderHDNumber_Object = MibTableColumn
ctxServiceProviderHDNumber = _CtxServiceProviderHDNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 1, 1, 5),
    _CtxServiceProviderHDNumber_Type()
)
ctxServiceProviderHDNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxServiceProviderHDNumber.setStatus("current")
if mibBuilder.loadTexts:
    ctxServiceProviderHDNumber.setDescription("This object specifies the service provider help desk number. This number is normally in the e.164 format.")
_CtxRegionTable_Object = MibTable
ctxRegionTable = _CtxRegionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ctxRegionTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionTable.setDescription("This table specifies the configuration information for regions as they are configured in the CTX System. A region is defined as a set of 'like' resources in terms of network latency, jitter, quality of service, etc. Normally a region is a geographic area such as Americas, Europe, or Asia Pacific, but a region can be a smaller set of like resources such as East and West regions.")
_CtxRegionEntry_Object = MibTableRow
ctxRegionEntry = _CtxRegionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2, 1)
)
ctxRegionEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionIndex"),
)
if mibBuilder.loadTexts:
    ctxRegionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionEntry.setDescription("Each entry describes a region entry as configured in the CTX System.")
_CtxRegionIndex_Type = CtxIndex
_CtxRegionIndex_Object = MibTableColumn
ctxRegionIndex = _CtxRegionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2, 1, 1),
    _CtxRegionIndex_Type()
)
ctxRegionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxRegionIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionIndex.setDescription("Region snmp instance configuration index.")
_CtxRegionKey_Type = CtxKeyId
_CtxRegionKey_Object = MibTableColumn
ctxRegionKey = _CtxRegionKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2, 1, 2),
    _CtxRegionKey_Type()
)
ctxRegionKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxRegionKey.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionKey.setDescription("This object specifies the region entry ID key as generated by the CTX System when the entry entry was configured.")


class _CtxRegionName_Type(DisplayString):
    """Custom type ctxRegionName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtxRegionName_Type.__name__ = "DisplayString"
_CtxRegionName_Object = MibTableColumn
ctxRegionName = _CtxRegionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2, 1, 3),
    _CtxRegionName_Type()
)
ctxRegionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxRegionName.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionName.setDescription("This object specifies the region name as configured in the CTX System.")


class _CtxRegionDescr_Type(OctetString):
    """Custom type ctxRegionDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtxRegionDescr_Type.__name__ = "OctetString"
_CtxRegionDescr_Object = MibTableColumn
ctxRegionDescr = _CtxRegionDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2, 1, 4),
    _CtxRegionDescr_Type()
)
ctxRegionDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxRegionDescr.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionDescr.setDescription("This object specifies the region description as configured in the CTX System.")
_CtxRegionServiceProviderKeyRef1_Type = CtxKeyId
_CtxRegionServiceProviderKeyRef1_Object = MibTableColumn
ctxRegionServiceProviderKeyRef1 = _CtxRegionServiceProviderKeyRef1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 2, 1, 5),
    _CtxRegionServiceProviderKeyRef1_Type()
)
ctxRegionServiceProviderKeyRef1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxRegionServiceProviderKeyRef1.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionServiceProviderKeyRef1.setReference("ctxServiceProviderKey")
if mibBuilder.loadTexts:
    ctxRegionServiceProviderKeyRef1.setDescription("This object references the ctxServiceProviderKey object from the ctxServiceProviderEntry table. This key matches the service provider key. This key provides an association reference to the service provider entry that is associated to this region entry. This object maybe null or empty if no reference is provided. See MIB description under 'Configuration Tables and Linking' for a detailed example.")
_CtxOrganizationTable_Object = MibTable
ctxOrganizationTable = _CtxOrganizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ctxOrganizationTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationTable.setDescription("This table specifies the configuration information for an organization as they are configured in the CTX System. Organization entries provide a logical grouping of customer endpoints and resources.")
_CtxOrganizationEntry_Object = MibTableRow
ctxOrganizationEntry = _CtxOrganizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1)
)
ctxOrganizationEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationIndex"),
)
if mibBuilder.loadTexts:
    ctxOrganizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationEntry.setDescription("Each entry represents an organization configuration entry as configured in the CTX system.")
_CtxOrganizationIndex_Type = CtxIndex
_CtxOrganizationIndex_Object = MibTableColumn
ctxOrganizationIndex = _CtxOrganizationIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 1),
    _CtxOrganizationIndex_Type()
)
ctxOrganizationIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxOrganizationIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationIndex.setDescription("Organization snmp instance configuration index.")
_CtxOrganizationKey_Type = CtxKeyId
_CtxOrganizationKey_Object = MibTableColumn
ctxOrganizationKey = _CtxOrganizationKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 2),
    _CtxOrganizationKey_Type()
)
ctxOrganizationKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxOrganizationKey.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationKey.setDescription("This object specifies the organization ID key as generated by the CTX System when the organization entry was configured.")


class _CtxOrganizationName_Type(DisplayString):
    """Custom type ctxOrganizationName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtxOrganizationName_Type.__name__ = "DisplayString"
_CtxOrganizationName_Object = MibTableColumn
ctxOrganizationName = _CtxOrganizationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 3),
    _CtxOrganizationName_Type()
)
ctxOrganizationName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxOrganizationName.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationName.setDescription("This object specifies the organization name as configured in the CTX System.")


class _CtxOrganizationDescr_Type(OctetString):
    """Custom type ctxOrganizationDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtxOrganizationDescr_Type.__name__ = "OctetString"
_CtxOrganizationDescr_Object = MibTableColumn
ctxOrganizationDescr = _CtxOrganizationDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 4),
    _CtxOrganizationDescr_Type()
)
ctxOrganizationDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxOrganizationDescr.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationDescr.setDescription("This object specifies the organization description as configured in the CTX System.")
_CtxOrganizationMaxPorts_Type = CtxPorts
_CtxOrganizationMaxPorts_Object = MibTableColumn
ctxOrganizationMaxPorts = _CtxOrganizationMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 5),
    _CtxOrganizationMaxPorts_Type()
)
ctxOrganizationMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxOrganizationMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationMaxPorts.setDescription("This object specifies the organization maximum ports for scheduled meetings. The value of 0 indicates undefined.")
_CtxOrganizationDirectDial_Type = TruthValue
_CtxOrganizationDirectDial_Object = MibTableColumn
ctxOrganizationDirectDial = _CtxOrganizationDirectDial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 6),
    _CtxOrganizationDirectDial_Type()
)
ctxOrganizationDirectDial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxOrganizationDirectDial.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationDirectDial.setDescription("This object specifies the organization direct dial enabled flag as configured in the CTX System. If direct dial calls are allowed, this value will be TRUE. If direct dial calls are not allowed, this value will be FALSE.")
_CtxOrganizationServiceProviderKeyRef1_Type = CtxKeyId
_CtxOrganizationServiceProviderKeyRef1_Object = MibTableColumn
ctxOrganizationServiceProviderKeyRef1 = _CtxOrganizationServiceProviderKeyRef1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 3, 1, 7),
    _CtxOrganizationServiceProviderKeyRef1_Type()
)
ctxOrganizationServiceProviderKeyRef1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxOrganizationServiceProviderKeyRef1.setStatus("current")
if mibBuilder.loadTexts:
    ctxOrganizationServiceProviderKeyRef1.setReference("ctxServiceProviderKey")
if mibBuilder.loadTexts:
    ctxOrganizationServiceProviderKeyRef1.setDescription("This object references the ctxServiceProviderKey object from the ctxServiceProviderEntry table. This key matches the service provider key. This key provides an association reference to the service provider entry that is associated to this region entry. This object maybe null or empty if no reference is provided. See MIB description under 'Configuration Tables and Linking' for a detailed example.")
_CtxResourceObjects_ObjectIdentity = ObjectIdentity
ctxResourceObjects = _CtxResourceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4)
)
_CtxResourceTable_Object = MibTable
ctxResourceTable = _CtxResourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ctxResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceTable.setDescription("This table specifies the configuration information for resources as they are configured in the CTX System. A resource is server or network device that the CTX System includes in configuration to provide call signaling, media services, scheduling, or other function. A resource may have additional configuration items, such as ctxSipConfigTable. Each of the other ctxResourceObjects tables are indexed by this resource entry. If a resource has SIP configurations, there will be a entry in the ctxSipConfigEntry indexed by this ctxResourceIndex. |- Service Providers - Logical grouping |-- Regions - Logical grouping | | | |--- Resources - General configs for resources | | that are common to all resources | | | |--- SIP Configs - SIP configurations such as | | SIP IP, port, and protocol | | | |--- Meeting Configs - Meeting configurations | | such as Min/Max meeting ID's | | | |--- Capacity Configs - Media port counts, | | large meeting support, etc.")
_CtxResourceEntry_Object = MibTableRow
ctxResourceEntry = _CtxResourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1)
)
ctxResourceEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
)
if mibBuilder.loadTexts:
    ctxResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceEntry.setDescription("Each entry represents a resource configuration entry as configured in the CTX system.")
_CtxResourceIndex_Type = CtxIndex
_CtxResourceIndex_Object = MibTableColumn
ctxResourceIndex = _CtxResourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 1),
    _CtxResourceIndex_Type()
)
ctxResourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxResourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceIndex.setDescription("Resource snmp instance configuration index.")
_CtxResourceKey_Type = CtxKeyId
_CtxResourceKey_Object = MibTableColumn
ctxResourceKey = _CtxResourceKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 2),
    _CtxResourceKey_Type()
)
ctxResourceKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceKey.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceKey.setDescription("This object specifies the resource ID key as generated by the CTX System when the resource entry was configured. This key is a globally unique across all configuration tables and entries. This key will persist upon restart and reboot.")


class _CtxResourceName_Type(DisplayString):
    """Custom type ctxResourceName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtxResourceName_Type.__name__ = "DisplayString"
_CtxResourceName_Object = MibTableColumn
ctxResourceName = _CtxResourceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 3),
    _CtxResourceName_Type()
)
ctxResourceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceName.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceName.setDescription("This object specifies the resource name as configured in the CTX System.")


class _CtxResourceDescr_Type(OctetString):
    """Custom type ctxResourceDescr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtxResourceDescr_Type.__name__ = "OctetString"
_CtxResourceDescr_Object = MibTableColumn
ctxResourceDescr = _CtxResourceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 4),
    _CtxResourceDescr_Type()
)
ctxResourceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceDescr.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceDescr.setDescription("This object specifies the resource configuration as configured in the CTX System.")
_CtxResourceMgmtIPType_Type = InetAddressType
_CtxResourceMgmtIPType_Object = MibTableColumn
ctxResourceMgmtIPType = _CtxResourceMgmtIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 5),
    _CtxResourceMgmtIPType_Type()
)
ctxResourceMgmtIPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceMgmtIPType.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceMgmtIPType.setDescription("This object specifies the management IP address type for the resource as configured in the CTX System.")
_CtxResourceMgmtIPAddr_Type = InetAddress
_CtxResourceMgmtIPAddr_Object = MibTableColumn
ctxResourceMgmtIPAddr = _CtxResourceMgmtIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 6),
    _CtxResourceMgmtIPAddr_Type()
)
ctxResourceMgmtIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceMgmtIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceMgmtIPAddr.setDescription("This object specifies the management IP for the resource as configured in the CTX System. This IP address is used for provisioning, monitoring, and resource probes. The IP address 0.0.0.0 will be used if the resource does not have a management IP address configured.")
_CtxResourceDeviceType_Type = CtxResourceType
_CtxResourceDeviceType_Object = MibTableColumn
ctxResourceDeviceType = _CtxResourceDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 7),
    _CtxResourceDeviceType_Type()
)
ctxResourceDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceDeviceType.setDescription("This object specifies the resource device type as configured in the CTX System.")
_CtxResourceRegionKeyRef1_Type = CtxKeyId
_CtxResourceRegionKeyRef1_Object = MibTableColumn
ctxResourceRegionKeyRef1 = _CtxResourceRegionKeyRef1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 1, 1, 8),
    _CtxResourceRegionKeyRef1_Type()
)
ctxResourceRegionKeyRef1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceRegionKeyRef1.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceRegionKeyRef1.setReference("ctxRegionKey")
if mibBuilder.loadTexts:
    ctxResourceRegionKeyRef1.setDescription("This object references the ctxRegionKey object from the ctxRegionEntry table. This key matches the region key. This key provides an association reference to the region entry that is associated to this resource entry. This object maybe null or empty if no reference is provided. See MIB description under 'Configuration Tables and Linking' for a detailed example.")
_CtxSipConfigTable_Object = MibTable
ctxSipConfigTable = _CtxSipConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 2)
)
if mibBuilder.loadTexts:
    ctxSipConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxSipConfigTable.setDescription("This table specifies the SIP configuration attributes for a resource. Only resources that have SIP attributes will have an entry in this table.")
_CtxSipConfigEntry_Object = MibTableRow
ctxSipConfigEntry = _CtxSipConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 2, 1)
)
ctxSipConfigEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
)
if mibBuilder.loadTexts:
    ctxSipConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxSipConfigEntry.setDescription("Each entry describes the SIP attributes for a resource as configured in the CTX System. As described in ctxResourceTable description, this table is indexed by the ctxResourceIndex. Only entries that have SIP attributes will have an entry in this table.")
_CtxSipIpType_Type = InetAddressType
_CtxSipIpType_Object = MibTableColumn
ctxSipIpType = _CtxSipIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 2, 1, 1),
    _CtxSipIpType_Type()
)
ctxSipIpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxSipIpType.setStatus("current")
if mibBuilder.loadTexts:
    ctxSipIpType.setDescription("This object specifies the SIP IP address type for the resource as configured in the CTX System.")
_CtxSipIpAddr_Type = InetAddress
_CtxSipIpAddr_Object = MibTableColumn
ctxSipIpAddr = _CtxSipIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 2, 1, 2),
    _CtxSipIpAddr_Type()
)
ctxSipIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxSipIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctxSipIpAddr.setDescription("This object specifies the SIP signaling IP for the resource as configured in the CTX System. This IP address is used for signaling and for SIP OPTION PING resource probes.")
_CtxSipPort_Type = CiscoPort
_CtxSipPort_Object = MibTableColumn
ctxSipPort = _CtxSipPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 2, 1, 3),
    _CtxSipPort_Type()
)
ctxSipPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxSipPort.setStatus("current")
if mibBuilder.loadTexts:
    ctxSipPort.setDescription("This object specifies the SIP port for the resource as configured in the CTX System.")
_CtxSipTransportProto_Type = CtxSIPProtocolType
_CtxSipTransportProto_Object = MibTableColumn
ctxSipTransportProto = _CtxSipTransportProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 2, 1, 4),
    _CtxSipTransportProto_Type()
)
ctxSipTransportProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxSipTransportProto.setStatus("current")
if mibBuilder.loadTexts:
    ctxSipTransportProto.setDescription("This object specifies the SIP transport protocol type as configured in the CTX System.")
_CtxMediaCapacityConfigTable_Object = MibTable
ctxMediaCapacityConfigTable = _CtxMediaCapacityConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 3)
)
if mibBuilder.loadTexts:
    ctxMediaCapacityConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxMediaCapacityConfigTable.setDescription("This table specifies the media capacity configuration attributes for a resource. Only resources that have media capacity attributes will have an entry in this table.")
_CtxMediaCapacityConfigEntry_Object = MibTableRow
ctxMediaCapacityConfigEntry = _CtxMediaCapacityConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 3, 1)
)
ctxMediaCapacityConfigEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
)
if mibBuilder.loadTexts:
    ctxMediaCapacityConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxMediaCapacityConfigEntry.setDescription("Each entry describes the media capacity attributes for a resource as configured in the CTX System. As described in ctxResourceTable description, this table is indexed by the ctxResourceIndex. Only entries that have media capacity attributes will have an entry in this table.")
_CtxMediaCapacityMaxPorts_Type = CtxPorts
_CtxMediaCapacityMaxPorts_Object = MibTableColumn
ctxMediaCapacityMaxPorts = _CtxMediaCapacityMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 3, 1, 1),
    _CtxMediaCapacityMaxPorts_Type()
)
ctxMediaCapacityMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxMediaCapacityMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxMediaCapacityMaxPorts.setDescription("This object specifies the maximum port capacity for the resource as configured in the CTX System.")
_CtxMediaCapacityLargeMeeting_Type = TruthValue
_CtxMediaCapacityLargeMeeting_Object = MibTableColumn
ctxMediaCapacityLargeMeeting = _CtxMediaCapacityLargeMeeting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 3, 1, 2),
    _CtxMediaCapacityLargeMeeting_Type()
)
ctxMediaCapacityLargeMeeting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxMediaCapacityLargeMeeting.setStatus("current")
if mibBuilder.loadTexts:
    ctxMediaCapacityLargeMeeting.setDescription("This object specifies the large meeting reservation allowed option for the resource as configured in the CTX System.")
_CtxMeetingConfigTable_Object = MibTable
ctxMeetingConfigTable = _CtxMeetingConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 4)
)
if mibBuilder.loadTexts:
    ctxMeetingConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxMeetingConfigTable.setDescription("This table specifies the meeting configuration attributes for a resource. Only resources that have meeting attributes will have an entry in this table.")
_CtxMeetingConfigEntry_Object = MibTableRow
ctxMeetingConfigEntry = _CtxMeetingConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 4, 1)
)
ctxMeetingConfigEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
)
if mibBuilder.loadTexts:
    ctxMeetingConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxMeetingConfigEntry.setDescription("Each entry describes the meeting attributes for a resource as configured in the CTX System. As described in ctxResourceTable description, this table is indexed by the ctxResourceIndex. Only entries that have meeting attributes will have an entry in this table.")


class _CtxMeetingConfigStaticMinId_Type(DisplayString):
    """Custom type ctxMeetingConfigStaticMinId based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_CtxMeetingConfigStaticMinId_Type.__name__ = "DisplayString"
_CtxMeetingConfigStaticMinId_Object = MibTableColumn
ctxMeetingConfigStaticMinId = _CtxMeetingConfigStaticMinId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 4, 1, 1),
    _CtxMeetingConfigStaticMinId_Type()
)
ctxMeetingConfigStaticMinId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxMeetingConfigStaticMinId.setStatus("current")
if mibBuilder.loadTexts:
    ctxMeetingConfigStaticMinId.setDescription("This object specifies the vendor specific minimum static meeting ID as configured in the CTX System.")


class _CtxMeetingConfigStaticMaxId_Type(DisplayString):
    """Custom type ctxMeetingConfigStaticMaxId based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_CtxMeetingConfigStaticMaxId_Type.__name__ = "DisplayString"
_CtxMeetingConfigStaticMaxId_Object = MibTableColumn
ctxMeetingConfigStaticMaxId = _CtxMeetingConfigStaticMaxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 4, 1, 2),
    _CtxMeetingConfigStaticMaxId_Type()
)
ctxMeetingConfigStaticMaxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxMeetingConfigStaticMaxId.setStatus("current")
if mibBuilder.loadTexts:
    ctxMeetingConfigStaticMaxId.setDescription("This object specifies the vendor specific maximum static meeting ID as configured in the CTX System.")


class _CtxMeetingConfigInterOpMinId_Type(DisplayString):
    """Custom type ctxMeetingConfigInterOpMinId based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_CtxMeetingConfigInterOpMinId_Type.__name__ = "DisplayString"
_CtxMeetingConfigInterOpMinId_Object = MibTableColumn
ctxMeetingConfigInterOpMinId = _CtxMeetingConfigInterOpMinId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 4, 1, 3),
    _CtxMeetingConfigInterOpMinId_Type()
)
ctxMeetingConfigInterOpMinId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxMeetingConfigInterOpMinId.setStatus("current")
if mibBuilder.loadTexts:
    ctxMeetingConfigInterOpMinId.setDescription("This object specifies the vendor specific minimum interOp meeting ID as configured in the CTX System.")


class _CtxMeetingConfigInterOpMaxId_Type(DisplayString):
    """Custom type ctxMeetingConfigInterOpMaxId based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_CtxMeetingConfigInterOpMaxId_Type.__name__ = "DisplayString"
_CtxMeetingConfigInterOpMaxId_Object = MibTableColumn
ctxMeetingConfigInterOpMaxId = _CtxMeetingConfigInterOpMaxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 4, 4, 1, 4),
    _CtxMeetingConfigInterOpMaxId_Type()
)
ctxMeetingConfigInterOpMaxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxMeetingConfigInterOpMaxId.setStatus("current")
if mibBuilder.loadTexts:
    ctxMeetingConfigInterOpMaxId.setDescription("This object specifies the vendor specific maximum interOp meeting ID as configured in the CTX System.")
_CtxClusterNodeTable_Object = MibTable
ctxClusterNodeTable = _CtxClusterNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ctxClusterNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeTable.setDescription("This table specifies the configuration information for cluster nodes as they are configured in the CTX System. A cluster node is a server within the CTX System, such as admin server, call engine server, or database server.")
_CtxClusterNodeEntry_Object = MibTableRow
ctxClusterNodeEntry = _CtxClusterNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1)
)
ctxClusterNodeEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeIndex"),
)
if mibBuilder.loadTexts:
    ctxClusterNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeEntry.setDescription("Each entry describes a cluster node entry as configured in the CTX System.")
_CtxClusterNodeIndex_Type = CtxIndex
_CtxClusterNodeIndex_Object = MibTableColumn
ctxClusterNodeIndex = _CtxClusterNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 1),
    _CtxClusterNodeIndex_Type()
)
ctxClusterNodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxClusterNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeIndex.setDescription("Cluster node snmp instance configuration index.")
_CtxClusterNodeKey_Type = CtxKeyId
_CtxClusterNodeKey_Object = MibTableColumn
ctxClusterNodeKey = _CtxClusterNodeKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 2),
    _CtxClusterNodeKey_Type()
)
ctxClusterNodeKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeKey.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeKey.setDescription("This object specifies the cluster node ID key as generated by the CTX System when the cluster node entry was configured.")


class _CtxClusterNodeName_Type(DisplayString):
    """Custom type ctxClusterNodeName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtxClusterNodeName_Type.__name__ = "DisplayString"
_CtxClusterNodeName_Object = MibTableColumn
ctxClusterNodeName = _CtxClusterNodeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 3),
    _CtxClusterNodeName_Type()
)
ctxClusterNodeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeName.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeName.setDescription("This object specifies the cluster node name as configured in the CTX system.")
_CtxClusterNodeHostName_Type = DisplayString
_CtxClusterNodeHostName_Object = MibTableColumn
ctxClusterNodeHostName = _CtxClusterNodeHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 4),
    _CtxClusterNodeHostName_Type()
)
ctxClusterNodeHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeHostName.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeHostName.setDescription("This object specifies the cluster node hostname as configured in the CTX System.")
_CtxClusterNodeIPType_Type = InetAddressType
_CtxClusterNodeIPType_Object = MibTableColumn
ctxClusterNodeIPType = _CtxClusterNodeIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 5),
    _CtxClusterNodeIPType_Type()
)
ctxClusterNodeIPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeIPType.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeIPType.setDescription("This object specifies the cluster node IP address type as configured in the CTX System.")
_CtxClusterNodeIPAddr_Type = InetAddress
_CtxClusterNodeIPAddr_Object = MibTableColumn
ctxClusterNodeIPAddr = _CtxClusterNodeIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 6),
    _CtxClusterNodeIPAddr_Type()
)
ctxClusterNodeIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeIPAddr.setDescription("This object specifies the cluster node IP address as configured in the CTX System.")


class _CtxClusterNodeClusterName_Type(DisplayString):
    """Custom type ctxClusterNodeClusterName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtxClusterNodeClusterName_Type.__name__ = "DisplayString"
_CtxClusterNodeClusterName_Object = MibTableColumn
ctxClusterNodeClusterName = _CtxClusterNodeClusterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 7),
    _CtxClusterNodeClusterName_Type()
)
ctxClusterNodeClusterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeClusterName.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeClusterName.setDescription("This object specifies the cluster node cluster name as configured in the CTX System.")
_CtxClusterNodeType_Type = CtxClusterNodeTypes
_CtxClusterNodeType_Object = MibTableColumn
ctxClusterNodeType = _CtxClusterNodeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 8),
    _CtxClusterNodeType_Type()
)
ctxClusterNodeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeType.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeType.setDescription("This object specifies the cluster node type as configured in the CTX System.")
_CtxClusterNodeOperState_Type = CtxResourceOperState
_CtxClusterNodeOperState_Object = MibTableColumn
ctxClusterNodeOperState = _CtxClusterNodeOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 1, 5, 1, 9),
    _CtxClusterNodeOperState_Type()
)
ctxClusterNodeOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxClusterNodeOperState.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeOperState.setDescription("This object specifies the operational state of the cluster node. The operational state is set by the CTX System based on configuration and proactive monitoring of the cluster node. See the textual convention CtxResourceOperState for a detail description of the various states.")
_CtxSystemStatusObjects_ObjectIdentity = ObjectIdentity
ctxSystemStatusObjects = _CtxSystemStatusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2)
)
_CtxAdminServersStatus_Type = CtxHealthStates
_CtxAdminServersStatus_Object = MibScalar
ctxAdminServersStatus = _CtxAdminServersStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2, 1),
    _CtxAdminServersStatus_Type()
)
ctxAdminServersStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAdminServersStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctxAdminServersStatus.setDescription("This object specifies an overall system health status state for the cluster admin server nodes. This state is an indicator of the CTX System functional health in terms of the admin functions. The ctxAdminServersStatusChg notification provides real-time alerts for when this state changes. A ctxNotifyMessage will detail the reason why the state changed.")
_CtxCallEnginesStatus_Type = CtxHealthStates
_CtxCallEnginesStatus_Object = MibScalar
ctxCallEnginesStatus = _CtxCallEnginesStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2, 2),
    _CtxCallEnginesStatus_Type()
)
ctxCallEnginesStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxCallEnginesStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctxCallEnginesStatus.setDescription("This object specifies an overall system health status state for the cluster engine server nodes. This state is an indicator of the CTX System functional health in terms of the call processing engine functions. The ctxCallEnginesStatusChg notification provides real-time alerts for when this state changes. A ctxNotifyMessage will detail the reason why the state changed.")
_CtxDatabaseServersStatus_Type = CtxHealthStates
_CtxDatabaseServersStatus_Object = MibScalar
ctxDatabaseServersStatus = _CtxDatabaseServersStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2, 3),
    _CtxDatabaseServersStatus_Type()
)
ctxDatabaseServersStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxDatabaseServersStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctxDatabaseServersStatus.setDescription("This object specifies an overall system health status state for the cluster database server nodes. This state is an indicator of the CTX System functional health in terms of the database server functions. The ctxDatabaseServersStatusChg notification provides real-time alerts for when this state changes. A ctxNotifyMessage will detail the reason why the state changed.")
_CtxResourceStatus_Type = CtxHealthStates
_CtxResourceStatus_Object = MibScalar
ctxResourceStatus = _CtxResourceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2, 4),
    _CtxResourceStatus_Type()
)
ctxResourceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceStatus.setDescription("This object specifies an overall system health status state for the resources configured. This state is an indicator of the CTX System functional health in terms of the resource dependencies. The ctxResourceStatusChg notification provides real-time alerts for when this state changes. A ctxNotifyMessage will detail the reason why the state changed.")
_CtxSystemConfigStatus_Type = CtxHealthStates
_CtxSystemConfigStatus_Object = MibScalar
ctxSystemConfigStatus = _CtxSystemConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2, 5),
    _CtxSystemConfigStatus_Type()
)
ctxSystemConfigStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxSystemConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctxSystemConfigStatus.setDescription("This object specifies an overall system health status state for the system configuration. This state is an indicator of the CTX System functional health in terms of the overall configuration. The ctxSystemConfigStatusChg notification provides real-time alerts for when this state changes. A ctxNotifyMessage will detail the reason why the state changed.")
_CtxSystemBackupStatus_Type = CtxHealthStates
_CtxSystemBackupStatus_Object = MibScalar
ctxSystemBackupStatus = _CtxSystemBackupStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 2, 6),
    _CtxSystemBackupStatus_Type()
)
ctxSystemBackupStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxSystemBackupStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctxSystemBackupStatus.setDescription("This object specifies an overall system health status state for the system backups. This state is an indicator of the CTX System functional health in terms of the overall system backups. The ctxBackupStatusChg notification provides real-time alerts for when this state changes. A ctxNotifyMessage will detail the reason why the state changed.")
_CtxStatisticsObjects_ObjectIdentity = ObjectIdentity
ctxStatisticsObjects = _CtxStatisticsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3)
)
_CtxResourceStatsTable_Object = MibTable
ctxResourceStatsTable = _CtxResourceStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ctxResourceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceStatsTable.setDescription("This table specifies the run-time resource statistics.")
_CtxResourceStatsEntry_Object = MibTableRow
ctxResourceStatsEntry = _CtxResourceStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 1, 1)
)
ctxResourceStatsEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
)
if mibBuilder.loadTexts:
    ctxResourceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceStatsEntry.setDescription("Each entry describes an individual resource and statistics for it. This table is indexed by the ctxResourceIndex. All resources will have an entry in this table to define common resource statistics, such as operational state.")
_CtxResourceOperState_Type = CtxResourceOperState
_CtxResourceOperState_Object = MibTableColumn
ctxResourceOperState = _CtxResourceOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 1, 1, 1),
    _CtxResourceOperState_Type()
)
ctxResourceOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceOperState.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceOperState.setDescription("This object specifies the operational state of the resource. The operational state is set by the CTX System based on configuration and proactive monitoring of the resource. See the textual convention CtxResourceOperState for a detail description of the various states.")
_CtxResourceUnavailTrans_Type = Counter32
_CtxResourceUnavailTrans_Object = MibTableColumn
ctxResourceUnavailTrans = _CtxResourceUnavailTrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 1, 1, 2),
    _CtxResourceUnavailTrans_Type()
)
ctxResourceUnavailTrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceUnavailTrans.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceUnavailTrans.setUnits("occurrences")
if mibBuilder.loadTexts:
    ctxResourceUnavailTrans.setDescription("This object specifies a counter that increments when the resource transitions to unreachable or failed state from another state. The management entity can use this to track the operational stability of the resource.")
_CtxResourceUnavailDuration_Type = Counter32
_CtxResourceUnavailDuration_Object = MibTableColumn
ctxResourceUnavailDuration = _CtxResourceUnavailDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 1, 1, 3),
    _CtxResourceUnavailDuration_Type()
)
ctxResourceUnavailDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceUnavailDuration.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceUnavailDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    ctxResourceUnavailDuration.setDescription("Defines the total time in seconds that the resource was in either the failed or unreachable states. This counter keeps track of time in seconds on how much the resource stays in the failed and unreachable states. The duration is accumulative from SNMP start time and will reset to zero when the snmp agent is restarted.")
_CtxResourceCallSetupFailures_Type = Counter32
_CtxResourceCallSetupFailures_Object = MibTableColumn
ctxResourceCallSetupFailures = _CtxResourceCallSetupFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 1, 1, 4),
    _CtxResourceCallSetupFailures_Type()
)
ctxResourceCallSetupFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxResourceCallSetupFailures.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceCallSetupFailures.setUnits("occurrences")
if mibBuilder.loadTexts:
    ctxResourceCallSetupFailures.setDescription("This object specifies a counter that increments every time a call fails to be setup correctly to this resource. Miss-dialed numbers are excluded and not considered a failure.")
_CtxAllocStatsTable_Object = MibTable
ctxAllocStatsTable = _CtxAllocStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ctxAllocStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocStatsTable.setDescription("This table specifies the run-time scheduling port allocation statistics.")
_CtxAllocStatsEntry_Object = MibTableRow
ctxAllocStatsEntry = _CtxAllocStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 2, 1)
)
ctxAllocStatsEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
)
if mibBuilder.loadTexts:
    ctxAllocStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocStatsEntry.setDescription("Each entry describes an individual resource and statistics for media port allocations. This table is indexed by the ctxResourceIndex. Only resources that require port allocations will have an entry in this table.")
_CtxAllocActivePorts_Type = CtxPorts
_CtxAllocActivePorts_Object = MibTableColumn
ctxAllocActivePorts = _CtxAllocActivePorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 2, 1, 1),
    _CtxAllocActivePorts_Type()
)
ctxAllocActivePorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocActivePorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocActivePorts.setDescription("This object identifies the active in-use ports for the resource.")
_CtxAllocAvailPorts_Type = CtxPorts
_CtxAllocAvailPorts_Object = MibTableColumn
ctxAllocAvailPorts = _CtxAllocAvailPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 2, 1, 2),
    _CtxAllocAvailPorts_Type()
)
ctxAllocAvailPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocAvailPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocAvailPorts.setDescription("This object identifies the available ports for the resource.")
_CtxAllocFailures_Type = Counter32
_CtxAllocFailures_Object = MibTableColumn
ctxAllocFailures = _CtxAllocFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 2, 1, 3),
    _CtxAllocFailures_Type()
)
ctxAllocFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocFailures.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocFailures.setUnits("failures")
if mibBuilder.loadTexts:
    ctxAllocFailures.setDescription("This object increments when there are not enough port resources available to process the requested allocation or if there is an error allocating the ports.")
_CtxAllocOutOfPorts_Type = Counter32
_CtxAllocOutOfPorts_Object = MibTableColumn
ctxAllocOutOfPorts = _CtxAllocOutOfPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 2, 1, 4),
    _CtxAllocOutOfPorts_Type()
)
ctxAllocOutOfPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocOutOfPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocOutOfPorts.setUnits("occurrences")
if mibBuilder.loadTexts:
    ctxAllocOutOfPorts.setDescription("This object increments when there are not enough port resources available to process the requested allocation.")
_CtxRegionStatsTable_Object = MibTable
ctxRegionStatsTable = _CtxRegionStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3)
)
if mibBuilder.loadTexts:
    ctxRegionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionStatsTable.setDescription("This table specifies the run-time statistics for regions for scheduling port allocations and call setup failures. This table is similar to the ctxAllocStatsTable table, except this table provides statistics per region for all resources.")
_CtxRegionStatsEntry_Object = MibTableRow
ctxRegionStatsEntry = _CtxRegionStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3, 1)
)
ctxRegionStatsEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionIndex"),
)
if mibBuilder.loadTexts:
    ctxRegionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionStatsEntry.setDescription("Each entry describes statistics for a region. This table is indexed by the ctxRegionIndex.")
_CtxRegionCallSetupFailures_Type = Counter32
_CtxRegionCallSetupFailures_Object = MibTableColumn
ctxRegionCallSetupFailures = _CtxRegionCallSetupFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3, 1, 1),
    _CtxRegionCallSetupFailures_Type()
)
ctxRegionCallSetupFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxRegionCallSetupFailures.setStatus("current")
if mibBuilder.loadTexts:
    ctxRegionCallSetupFailures.setUnits("failures")
if mibBuilder.loadTexts:
    ctxRegionCallSetupFailures.setDescription("This object specifies a counter that increments every time a call fails to be setup correctly in this region. Mis-dialed numbers are excluded and not considered a failure.")
_CtxAllocPoolActivePorts_Type = CtxPorts
_CtxAllocPoolActivePorts_Object = MibTableColumn
ctxAllocPoolActivePorts = _CtxAllocPoolActivePorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3, 1, 2),
    _CtxAllocPoolActivePorts_Type()
)
ctxAllocPoolActivePorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocPoolActivePorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocPoolActivePorts.setDescription("This object identifies the active in-use ports for the region.")
_CtxAllocPoolAvailPorts_Type = CtxPorts
_CtxAllocPoolAvailPorts_Object = MibTableColumn
ctxAllocPoolAvailPorts = _CtxAllocPoolAvailPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3, 1, 3),
    _CtxAllocPoolAvailPorts_Type()
)
ctxAllocPoolAvailPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocPoolAvailPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocPoolAvailPorts.setDescription("This object identifies the available ports for resources within the region.")
_CtxAllocPoolAllocFailures_Type = Counter32
_CtxAllocPoolAllocFailures_Object = MibTableColumn
ctxAllocPoolAllocFailures = _CtxAllocPoolAllocFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3, 1, 4),
    _CtxAllocPoolAllocFailures_Type()
)
ctxAllocPoolAllocFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocPoolAllocFailures.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocPoolAllocFailures.setUnits("failures")
if mibBuilder.loadTexts:
    ctxAllocPoolAllocFailures.setDescription("This object increments when there are not enough port resources available to process the requested allocation or if there is an error allocating the port for the given region.")
_CtxAllocPoolAllocOutOfPorts_Type = Counter32
_CtxAllocPoolAllocOutOfPorts_Object = MibTableColumn
ctxAllocPoolAllocOutOfPorts = _CtxAllocPoolAllocOutOfPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 3, 1, 5),
    _CtxAllocPoolAllocOutOfPorts_Type()
)
ctxAllocPoolAllocOutOfPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxAllocPoolAllocOutOfPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxAllocPoolAllocOutOfPorts.setUnits("occurrences")
if mibBuilder.loadTexts:
    ctxAllocPoolAllocOutOfPorts.setDescription("This object increments when there are not enough port resources available to process the requested allocation for the given region resource pool.")
_CtxAllocPeakHistory_ObjectIdentity = ObjectIdentity
ctxAllocPeakHistory = _CtxAllocPeakHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4)
)


class _CtxPeakHistMaxIntervals_Type(Unsigned32):
    """Custom type ctxPeakHistMaxIntervals based on Unsigned32"""
    defaultValue = 96

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 1440),
    )


_CtxPeakHistMaxIntervals_Type.__name__ = "Unsigned32"
_CtxPeakHistMaxIntervals_Object = MibScalar
ctxPeakHistMaxIntervals = _CtxPeakHistMaxIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 1),
    _CtxPeakHistMaxIntervals_Type()
)
ctxPeakHistMaxIntervals.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxPeakHistMaxIntervals.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistMaxIntervals.setUnits("intervals")
if mibBuilder.loadTexts:
    ctxPeakHistMaxIntervals.setDescription("This object specifies the number of time intervals kept in the history tables ctxPeakHistAllocTable and ctxPeakHistAllocPoolTable. The default is 96 intervals. 96 intervals at the ctxPeakHistIntTime default of 15 minutes stores peak values for 24 hours. A value of 0 will disable peak history tables from collecting data. The minimum value is 5 with a maximum of 1440. Changing this value will reset and clear both ctxPeakHistAllocTable and ctxPeakHistAllocPoolTable table entries.")


class _CtxPeakHistIntTime_Type(Unsigned32):
    """Custom type ctxPeakHistIntTime based on Unsigned32"""
    defaultValue = 15

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1440),
    )


_CtxPeakHistIntTime_Type.__name__ = "Unsigned32"
_CtxPeakHistIntTime_Object = MibScalar
ctxPeakHistIntTime = _CtxPeakHistIntTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 2),
    _CtxPeakHistIntTime_Type()
)
ctxPeakHistIntTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxPeakHistIntTime.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistIntTime.setUnits("minutes")
if mibBuilder.loadTexts:
    ctxPeakHistIntTime.setDescription("This object specifies the time interval in minutes. Default is 15 minutes. The minimum interval time is 1 and the maximum is 1440 minutes. Changing this value will reset and clear both ctxPeakHistAllocTable and ctxPeakHistAllocPoolTable table entries.")
_CtxPeakHistAllocTable_Object = MibTable
ctxPeakHistAllocTable = _CtxPeakHistAllocTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 3)
)
if mibBuilder.loadTexts:
    ctxPeakHistAllocTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocTable.setDescription("This table specifies the run-time peak statistics for resource port allocations. This table contains peak port allocations per resource for ctxHistMaxIntervals. The management entity can use this table to monitor the peak port allocations per interval. Setting ctxPeakHistMaxIntervals to 0 will disable this table and clear all entries in table.")
_CtxPeakHistAllocEntry_Object = MibTableRow
ctxPeakHistAllocEntry = _CtxPeakHistAllocEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 3, 1)
)
ctxPeakHistAllocEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceIndex"),
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistAllocIntIndex"),
)
if mibBuilder.loadTexts:
    ctxPeakHistAllocEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocEntry.setDescription("Each entry describes a single peak time interval per resource. This table is indexed by the ctxResourceIndex and ctxPeakHistAllocIntIndex. Only resources that have port allocations will have an entry in this table.")


class _CtxPeakHistAllocIntIndex_Type(Integer32):
    """Custom type ctxPeakHistAllocIntIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CtxPeakHistAllocIntIndex_Type.__name__ = "Integer32"
_CtxPeakHistAllocIntIndex_Object = MibTableColumn
ctxPeakHistAllocIntIndex = _CtxPeakHistAllocIntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 3, 1, 1),
    _CtxPeakHistAllocIntIndex_Type()
)
ctxPeakHistAllocIntIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxPeakHistAllocIntIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocIntIndex.setDescription("A monotonically increasing integer which is incremented for every interval. Based on the allowed interval length the object will not wrap for life of Device. The intent of this object is to allow network management applications a mechanism that allows them to collect only those newly added interval. The network management application only needs to save the index of the last received interval and use it as a starting point when data is next collected from this table.")
_CtxPeakHistAllocTS_Type = TimeStamp
_CtxPeakHistAllocTS_Object = MibTableColumn
ctxPeakHistAllocTS = _CtxPeakHistAllocTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 3, 1, 2),
    _CtxPeakHistAllocTS_Type()
)
ctxPeakHistAllocTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxPeakHistAllocTS.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocTS.setDescription("This object specifies the start timestamp of the interval. The interval end time is this time plus the ctxPeakHistIntTime.")
_CtxPeakHistAllocPorts_Type = CtxPorts
_CtxPeakHistAllocPorts_Object = MibTableColumn
ctxPeakHistAllocPorts = _CtxPeakHistAllocPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 3, 1, 3),
    _CtxPeakHistAllocPorts_Type()
)
ctxPeakHistAllocPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPorts.setUnits("ports")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPorts.setDescription("This object specifies the peak ports for the given interval. This is the maximum port count during the interval time period.")
_CtxPeakHistAllocPoolTable_Object = MibTable
ctxPeakHistAllocPoolTable = _CtxPeakHistAllocPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 4)
)
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolTable.setDescription("This table specifies the run-time peak port allocation statistics for all resources within a region. This table contains peak port allocations per region for ctxHistMaxIntervals. The management entity can use this table to monitor the peak port allocations per interval. Setting ctxPeakHistMaxIntervals to 0 will disable this table and clear all entries in table.")
_CtxPeakHistAllocPoolEntry_Object = MibTableRow
ctxPeakHistAllocPoolEntry = _CtxPeakHistAllocPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 4, 1)
)
ctxPeakHistAllocPoolEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionIndex"),
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistAllocPoolIntIndex"),
)
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolEntry.setDescription("Each entry describes a single peak time interval per region. This table is indexed by the ctxRegionIndex and ctxPeakHistAllocPoolIntIndex.")


class _CtxPeakHistAllocPoolIntIndex_Type(Integer32):
    """Custom type ctxPeakHistAllocPoolIntIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CtxPeakHistAllocPoolIntIndex_Type.__name__ = "Integer32"
_CtxPeakHistAllocPoolIntIndex_Object = MibTableColumn
ctxPeakHistAllocPoolIntIndex = _CtxPeakHistAllocPoolIntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 4, 1, 1),
    _CtxPeakHistAllocPoolIntIndex_Type()
)
ctxPeakHistAllocPoolIntIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolIntIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolIntIndex.setDescription("A monotonically increasing integer which is incremented for every interval. Based on the allowed interval length the object will not wrap for life of Device. The intent of this object is to allow network management applications a mechanism that allows them to collect only those newly added interval. The network management application only needs to save the index of the last received interval and use it as a starting point when data is next collected from this table.")
_CtxPeakHistAllocPoolTS_Type = TimeStamp
_CtxPeakHistAllocPoolTS_Object = MibTableColumn
ctxPeakHistAllocPoolTS = _CtxPeakHistAllocPoolTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 4, 1, 2),
    _CtxPeakHistAllocPoolTS_Type()
)
ctxPeakHistAllocPoolTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolTS.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolTS.setDescription("This object specifies the start timestamp of the interval. The interval end time is this time plus the ctxPeakHistIntTime.")
_CtxPeakHistAllocPoolPorts_Type = CtxPorts
_CtxPeakHistAllocPoolPorts_Object = MibTableColumn
ctxPeakHistAllocPoolPorts = _CtxPeakHistAllocPoolPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 3, 4, 4, 1, 3),
    _CtxPeakHistAllocPoolPorts_Type()
)
ctxPeakHistAllocPoolPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolPorts.setStatus("current")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolPorts.setUnits("ports")
if mibBuilder.loadTexts:
    ctxPeakHistAllocPoolPorts.setDescription("This object specifies the peak ports for the given interval. This is the maximum port count during the interval time period.")
_CtxEventHistory_ObjectIdentity = ObjectIdentity
ctxEventHistory = _CtxEventHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4)
)


class _CtxErrorHistoryTableSize_Type(Unsigned32):
    """Custom type ctxErrorHistoryTableSize based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(25, 2500),
    )


_CtxErrorHistoryTableSize_Type.__name__ = "Unsigned32"
_CtxErrorHistoryTableSize_Object = MibScalar
ctxErrorHistoryTableSize = _CtxErrorHistoryTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 1),
    _CtxErrorHistoryTableSize_Type()
)
ctxErrorHistoryTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxErrorHistoryTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorHistoryTableSize.setDescription("This object specifies the number of entries that the ctxErrorHistoryTable can contain. When the capacity of the ctxErrorHistoryTable is reached, the oldest entry in the table will be deleted in order to accommodate the new entry. A value of '0' disables the history table. The default value is set to 100 entries.")


class _CtxErrorHistoryMaxSeverity_Type(SyslogSeverity):
    """Custom type ctxErrorHistoryMaxSeverity based on SyslogSeverity"""
    defaultValue = 6


_CtxErrorHistoryMaxSeverity_Type.__name__ = "SyslogSeverity"
_CtxErrorHistoryMaxSeverity_Object = MibScalar
ctxErrorHistoryMaxSeverity = _CtxErrorHistoryMaxSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 2),
    _CtxErrorHistoryMaxSeverity_Type()
)
ctxErrorHistoryMaxSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxErrorHistoryMaxSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorHistoryMaxSeverity.setDescription("Defines the maximum severity of the event messages that the history table will contain. The default is notice(5), which can be changed by setting the object.")
_CtxErrorHistoryLastIndex_Type = CtxIndex
_CtxErrorHistoryLastIndex_Object = MibScalar
ctxErrorHistoryLastIndex = _CtxErrorHistoryLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 3),
    _CtxErrorHistoryLastIndex_Type()
)
ctxErrorHistoryLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorHistoryLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorHistoryLastIndex.setDescription("This object specifies the value of the ctxErrorIndex object corresponding to the last entry added into the table. The management entity can use this object to determine if a new entry has been added into the ctxErrorHistoryTable.")
_CtxErrorHistoryTable_Object = MibTable
ctxErrorHistoryTable = _CtxErrorHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4)
)
if mibBuilder.loadTexts:
    ctxErrorHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorHistoryTable.setDescription("This table contains a history of alarms and events generated by the CTX system. This table is a real-time history table of alarms and events for the CTX System. When the table reaches its capacity specified in ctxErrorHistoryTableSize, the agent will purge the oldest entry. The management entity can receive real-time events when an object is inserted into this table by configuring ctxErrorHistoryEventNotifyEnable to TRUE and receiving ctxErrorHistoryEvent notifications")
_CtxErrorHistoryEntry_Object = MibTableRow
ctxErrorHistoryEntry = _CtxErrorHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1)
)
ctxErrorHistoryEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorIndex"),
)
if mibBuilder.loadTexts:
    ctxErrorHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorHistoryEntry.setDescription("An entry is an event that was generated by the CTX System. Events can be traps that were sent and other log messages.")
_CtxErrorIndex_Type = CtxIndex
_CtxErrorIndex_Object = MibTableColumn
ctxErrorIndex = _CtxErrorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 1),
    _CtxErrorIndex_Type()
)
ctxErrorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctxErrorIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorIndex.setDescription("Error history snmp instance index.")
_CtxErrorKey_Type = CtxKeyId
_CtxErrorKey_Object = MibTableColumn
ctxErrorKey = _CtxErrorKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 2),
    _CtxErrorKey_Type()
)
ctxErrorKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorKey.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorKey.setDescription("This object specifies the error history key id. A empty string maybe used if the key is not present.")
_CtxErrorTimeStamp_Type = TimeStamp
_CtxErrorTimeStamp_Object = MibTableColumn
ctxErrorTimeStamp = _CtxErrorTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 3),
    _CtxErrorTimeStamp_Type()
)
ctxErrorTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorTimeStamp.setDescription("This object indicates the timestamp when the message or the notification is generated by the CTX system. The timestamp is UTC.")
_CtxErrorSeverity_Type = SyslogSeverity
_CtxErrorSeverity_Object = MibTableColumn
ctxErrorSeverity = _CtxErrorSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 4),
    _CtxErrorSeverity_Type()
)
ctxErrorSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorSeverity.setDescription("This object specifies the severity for the given message.")


class _CtxErrorAppName_Type(DisplayString):
    """Custom type ctxErrorAppName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 48),
    )


_CtxErrorAppName_Type.__name__ = "DisplayString"
_CtxErrorAppName_Object = MibTableColumn
ctxErrorAppName = _CtxErrorAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 5),
    _CtxErrorAppName_Type()
)
ctxErrorAppName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorAppName.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorAppName.setDescription("This object specifies the application name for the message. AppNames are documented in the CTX System user guide.")


class _CtxErrorAlarmId_Type(DisplayString):
    """Custom type ctxErrorAlarmId based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CtxErrorAlarmId_Type.__name__ = "DisplayString"
_CtxErrorAlarmId_Object = MibTableColumn
ctxErrorAlarmId = _CtxErrorAlarmId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 6),
    _CtxErrorAlarmId_Type()
)
ctxErrorAlarmId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorAlarmId.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorAlarmId.setDescription("This object specifies the alarm ID for the event as generated by the CTX System. Alarm ID's are documented in the CTX System user guide.")
_CtxErrorAttrValStr_Type = DisplayString
_CtxErrorAttrValStr_Object = MibTableColumn
ctxErrorAttrValStr = _CtxErrorAttrValStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 7),
    _CtxErrorAttrValStr_Type()
)
ctxErrorAttrValStr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorAttrValStr.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorAttrValStr.setDescription("This object specifies an attribute value pair in the format of attr=value [attr=value ...]. This string is limited to 255 characters. If the attribute value string is larger than 255 characters, the string will be truncated to 254 characters and an '*' will be inserted as the 255th character as a way to indicate the message was truncated. Attributes and associated values are documented in the CTX System user guide.")
_CtxErrorMessage_Type = DisplayString
_CtxErrorMessage_Object = MibTableColumn
ctxErrorMessage = _CtxErrorMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 4, 4, 1, 8),
    _CtxErrorMessage_Type()
)
ctxErrorMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctxErrorMessage.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorMessage.setDescription("This object specifies the message text for the event. This string is limited to 255 characters. If the message string is larger than 255 characters, the string will be truncated to 254 characters and an '*' will be inserted as the 255th character as a way to indicate the message was truncated.")
_CtxNotifyObjects_ObjectIdentity = ObjectIdentity
ctxNotifyObjects = _CtxNotifyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5)
)
_CtxNotifyMessage_Type = DisplayString
_CtxNotifyMessage_Object = MibScalar
ctxNotifyMessage = _CtxNotifyMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 1),
    _CtxNotifyMessage_Type()
)
ctxNotifyMessage.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctxNotifyMessage.setStatus("current")
if mibBuilder.loadTexts:
    ctxNotifyMessage.setDescription("This object specifies a message text for the notification that is sent. This message will indicate a short description detailing the cause for the trap. This is intended as value added information for operational support staff, such as value added information in a ticket that is generated for this trap. Event and trap de-duplication systems should ignore this varbind as this entry will vary. De-duplication should be performed on the other varbinds and should exclude both ctxNotifyMesssage and ctxNotifyState.")
_CtxNotifyConfigObjects_ObjectIdentity = ObjectIdentity
ctxNotifyConfigObjects = _CtxNotifyConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2)
)


class _CtxStatusChangeNotifyEnable_Type(TruthValue):
    """Custom type ctxStatusChangeNotifyEnable based on TruthValue"""
    defaultValue = 1


_CtxStatusChangeNotifyEnable_Type.__name__ = "TruthValue"
_CtxStatusChangeNotifyEnable_Object = MibScalar
ctxStatusChangeNotifyEnable = _CtxStatusChangeNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 1),
    _CtxStatusChangeNotifyEnable_Type()
)
ctxStatusChangeNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxStatusChangeNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxStatusChangeNotifyEnable.setDescription("This object specifies if the status change traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. Default is true/enabled. This object controls the generation of the following notifications: ciscoCTXSysAdminServersStatusChg, ciscoCTXSysDatabaseServersStatusChg, ciscoCTXSysCallEnginesStatusChg, ciscoCTXSysResourceStatusChg, ciscoCTXSysSystemConfigStatusChg, ciscoCTXSysSystemBackupStatusChg")


class _CtxLicenseAlarmNotifyEnable_Type(TruthValue):
    """Custom type ctxLicenseAlarmNotifyEnable based on TruthValue"""
    defaultValue = 1


_CtxLicenseAlarmNotifyEnable_Type.__name__ = "TruthValue"
_CtxLicenseAlarmNotifyEnable_Object = MibScalar
ctxLicenseAlarmNotifyEnable = _CtxLicenseAlarmNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 2),
    _CtxLicenseAlarmNotifyEnable_Type()
)
ctxLicenseAlarmNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxLicenseAlarmNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxLicenseAlarmNotifyEnable.setDescription("This object specifies if the license alarm traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. Default is true/enabled. This object controls the generation of the following notifications: ciscoCTXSysLicenseFailure")


class _CtxAuthFailureNotifyEnable_Type(TruthValue):
    """Custom type ctxAuthFailureNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtxAuthFailureNotifyEnable_Type.__name__ = "TruthValue"
_CtxAuthFailureNotifyEnable_Object = MibScalar
ctxAuthFailureNotifyEnable = _CtxAuthFailureNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 3),
    _CtxAuthFailureNotifyEnable_Type()
)
ctxAuthFailureNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxAuthFailureNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxAuthFailureNotifyEnable.setDescription("This object specifies if the authentication failure traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. The default setting for authentication failures is FALSE/disabled in order to prevent unnecessary event flooding. This object controls the generation of the following notifications: ciscoCTXSysUserAuthFailure")


class _CtxClusterNodeAlarmNotifyEnable_Type(TruthValue):
    """Custom type ctxClusterNodeAlarmNotifyEnable based on TruthValue"""
    defaultValue = 1


_CtxClusterNodeAlarmNotifyEnable_Type.__name__ = "TruthValue"
_CtxClusterNodeAlarmNotifyEnable_Object = MibScalar
ctxClusterNodeAlarmNotifyEnable = _CtxClusterNodeAlarmNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 4),
    _CtxClusterNodeAlarmNotifyEnable_Type()
)
ctxClusterNodeAlarmNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxClusterNodeAlarmNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxClusterNodeAlarmNotifyEnable.setDescription("This object specifies if the cluster node alarm traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. Default is true/enabled. This object controls the generation of the following notifications: ciscoCTXSysClusterNodeDown, ciscoCTXSysClusterNodeUp")


class _CtxResourceAlarmNotifyEnable_Type(TruthValue):
    """Custom type ctxResourceAlarmNotifyEnable based on TruthValue"""
    defaultValue = 1


_CtxResourceAlarmNotifyEnable_Type.__name__ = "TruthValue"
_CtxResourceAlarmNotifyEnable_Object = MibScalar
ctxResourceAlarmNotifyEnable = _CtxResourceAlarmNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 5),
    _CtxResourceAlarmNotifyEnable_Type()
)
ctxResourceAlarmNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxResourceAlarmNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxResourceAlarmNotifyEnable.setDescription("This object specifies if the resource alarm traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. Default is true/enabled. This object controls the generation of the following notifications: ciscoCTXSysResourceDown, ciscoCTXSysResourceUp, ciscoCTXSysResourceAllocFailure")


class _CtxCallFailureNotifyEnable_Type(TruthValue):
    """Custom type ctxCallFailureNotifyEnable based on TruthValue"""
    defaultValue = 1


_CtxCallFailureNotifyEnable_Type.__name__ = "TruthValue"
_CtxCallFailureNotifyEnable_Object = MibScalar
ctxCallFailureNotifyEnable = _CtxCallFailureNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 6),
    _CtxCallFailureNotifyEnable_Type()
)
ctxCallFailureNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxCallFailureNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxCallFailureNotifyEnable.setDescription("This object specifies if the call failure traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. Default is true/enabled. This object controls the generation of the following notifications: ciscoCTXSysCallSetupFailure, ciscoCTXSysCallAbnormalDisconnect")


class _CtxErrorHistoryEventNotifyEnable_Type(TruthValue):
    """Custom type ctxErrorHistoryEventNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtxErrorHistoryEventNotifyEnable_Type.__name__ = "TruthValue"
_CtxErrorHistoryEventNotifyEnable_Object = MibScalar
ctxErrorHistoryEventNotifyEnable = _CtxErrorHistoryEventNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 1, 5, 2, 7),
    _CtxErrorHistoryEventNotifyEnable_Type()
)
ctxErrorHistoryEventNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctxErrorHistoryEventNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctxErrorHistoryEventNotifyEnable.setDescription("This object specifies if the error event history traps should be enabled or disabled. Setting this to TRUE will enable the notifications. Setting this to FALSE will disable the notifications. Notifications and other error logs are logged in the error history table. Enabling this may cause duplication for events that are in duplicate of other notifications. This may be the desired behavior of the management system. Use ctxErrorHistoryMaxSeverity to specify the maximum severity level to be logged and sent via a notification. Sending error history notifications are disabled by default. This object controls the generation of the following notifications: ciscoCTXSysErrorHistoryEvent")
_CiscoTelepresenceExchangeSystemMIBConform_ObjectIdentity = ObjectIdentity
ciscoTelepresenceExchangeSystemMIBConform = _CiscoTelepresenceExchangeSystemMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7)
)
_CiscoTelepresenceExchangeSystemMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTelepresenceExchangeSystemMIBCompliances = _CiscoTelepresenceExchangeSystemMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 1)
)
_CiscoTelepresenceExchangeSystemMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTelepresenceExchangeSystemMIBGroups = _CiscoTelepresenceExchangeSystemMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2)
)

# Managed Objects groups

ciscoTelepresenceExchangeSystemMIBStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2, 1)
)
ciscoTelepresenceExchangeSystemMIBStatusGroup.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAdminServersStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxCallEnginesStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxDatabaseServersStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSystemConfigStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSystemBackupStatus"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBStatusGroup.setDescription("CTX System status object group.")

ciscoTelepresenceExchangeSystemMIBConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2, 2)
)
ciscoTelepresenceExchangeSystemMIBConfigGroup.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxServiceProviderName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxServiceProviderDescr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxServiceProviderHDNumber"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionDescr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationDescr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationMaxPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationDirectDial"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDescr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceMgmtIPType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceMgmtIPAddr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDeviceType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSipIpType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSipIpAddr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSipPort"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSipTransportProto"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxMediaCapacityMaxPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxMediaCapacityLargeMeeting"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeHostName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeIPType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeIPAddr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeClusterName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxServiceProviderKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionServiceProviderKeyRef1"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxOrganizationServiceProviderKeyRef1"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceRegionKeyRef1"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeOperState"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxMeetingConfigStaticMinId"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxMeetingConfigStaticMaxId"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxMeetingConfigInterOpMinId"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxMeetingConfigInterOpMaxId"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBConfigGroup.setDescription("CTX System configuration object group.")

ciscoTelePresenceExchangeSystemMIBStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2, 3)
)
ciscoTelePresenceExchangeSystemMIBStatsGroup.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceUnavailTrans"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocActivePorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocAvailPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocPoolActivePorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocPoolAvailPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocFailures"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocPoolAllocFailures"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceCallSetupFailures"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionCallSetupFailures"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocOutOfPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAllocPoolAllocOutOfPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceOperState"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceUnavailDuration"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistMaxIntervals"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistIntTime"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistAllocTS"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistAllocPorts"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistAllocPoolTS"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxPeakHistAllocPoolPorts"))
)
if mibBuilder.loadTexts:
    ciscoTelePresenceExchangeSystemMIBStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTelePresenceExchangeSystemMIBStatsGroup.setDescription("Statistics object group.")

ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2, 4)
)
ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxStatusChangeNotifyEnable"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxLicenseAlarmNotifyEnable"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAuthFailureNotifyEnable"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeAlarmNotifyEnable"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceAlarmNotifyEnable"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxCallFailureNotifyEnable"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorHistoryEventNotifyEnable"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup.setDescription("CTX System notify objects.")

ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2, 5)
)
ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorHistoryTableSize"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorHistoryMaxSeverity"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorHistoryLastIndex"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorTimeStamp"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorSeverity"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorMessage"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorAppName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorAlarmId"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorAttrValStr"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup.setDescription("CTX System error history table objects.")


# Notification objects

ciscoCTXSysAdminServersStatusChg = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 1)
)
ciscoCTXSysAdminServersStatusChg.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxAdminServersStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysAdminServersStatusChg.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysAdminServersStatusChg.setDescription("This notification is sent when the ctxAdminServersStatus changes. ctxStatusChangeNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysDatabaseServersStatusChg = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 2)
)
ciscoCTXSysDatabaseServersStatusChg.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxDatabaseServersStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysDatabaseServersStatusChg.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysDatabaseServersStatusChg.setDescription("This notification is sent when the ctxDatabaseServerStatus changes. ctxStatusChangeNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysCallEnginesStatusChg = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 3)
)
ciscoCTXSysCallEnginesStatusChg.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxCallEnginesStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysCallEnginesStatusChg.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysCallEnginesStatusChg.setDescription("This notification is sent when the ctxCallEnginesStatus changes. ctxStatusChangeNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysResourceStatusChg = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 4)
)
ciscoCTXSysResourceStatusChg.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysResourceStatusChg.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysResourceStatusChg.setDescription("This notification is sent when the ctxResourceStatus changes. ctxStatusChangeNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysSystemConfigStatusChg = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 5)
)
ciscoCTXSysSystemConfigStatusChg.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSystemConfigStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysSystemConfigStatusChg.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysSystemConfigStatusChg.setDescription("This notification is sent when the ctxSystemConfigStatus changes. ctxStatusChangeNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysSystemBackupStatusChg = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 6)
)
ciscoCTXSysSystemBackupStatusChg.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxSystemBackupStatus"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysSystemBackupStatusChg.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysSystemBackupStatusChg.setDescription("This notification is sent when the ctxSystemBackupStatus changes. ctxStatusChangeNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysLicenseFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 7)
)
ciscoCTXSysLicenseFailure.setObjects(
    ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage")
)
if mibBuilder.loadTexts:
    ciscoCTXSysLicenseFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysLicenseFailure.setDescription("This notification is sent for the following license violation failures: 1. DEMO License Errors a. Warnings 5 days prior to Demo License expiration if the user has not installed a permanent license. b. Error message immediately after the Demo License expiration if the user has not installed a permanent license. 2. Volume Based Licensing Errors a. Warning message that the system is reaching the license capacity if using more than 75% of current licenses b. Error Message that the system is violating the current licensing capacity and will soon start rejecting the calls if using more than 100% and less than 150% of available licenses c. Error message that the system will reject calls if claiming more than 150% of available licenses. ctxLicenseAlarmNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysUserAuthFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 8)
)
ciscoCTXSysUserAuthFailure.setObjects(
    ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage")
)
if mibBuilder.loadTexts:
    ciscoCTXSysUserAuthFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysUserAuthFailure.setDescription("This notification will be sent when a user authentication failure results in CTX System. 1. User authentication errors while trying to log into the CTX System Admin UI. 2. User authentication errors while trying to log into the CTX System CLI. ctxAuthFailureNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysClusterNodeDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 9)
)
ciscoCTXSysClusterNodeDown.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysClusterNodeDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysClusterNodeDown.setDescription("This notification will be sent when there is a network connectivity or probe monitor failure to the cluster node from the admin server. ctxClusterNodeAlarmNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysClusterNodeUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 10)
)
ciscoCTXSysClusterNodeUp.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxClusterNodeName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysClusterNodeUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysClusterNodeUp.setDescription("This notification will be sent when the cluster node connectivity is restored or when the probe monitor is successful in monitoring the node after being down. ctxClusterNodeAlarmNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysResourceDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 11)
)
ciscoCTXSysResourceDown.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDeviceType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysResourceDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysResourceDown.setDescription("This notification will be sent when there is a network connectivity or probe monitor failure to the resource. This can be a SIP OPTION PING, XMLRPC, or network connectivity failure. The ctxNotifyMessage will contain the failure details. ctxResourceAlarmNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysResourceUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 12)
)
ciscoCTXSysResourceUp.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDeviceType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysResourceUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysResourceUp.setDescription("This notification will be sent when the resource connectivity is restored or when the probe monitor is successful in monitoring the resource after being down. ctxResourceAlarmNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysResourceAllocFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 13)
)
ciscoCTXSysResourceAllocFailure.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDeviceType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxRegionKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysResourceAllocFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysResourceAllocFailure.setDescription("This notification will be sent when a resource allocation failure occurs. ctxResourceAlarmNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysCallSetupFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 14)
)
ciscoCTXSysCallSetupFailure.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDeviceType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysCallSetupFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysCallSetupFailure.setDescription("This notification will be sent when there is a call setup/routing failure between the CTX System and a resource. The cause for the setup failure will be detailed in ctxNotifyMessage. ctxCallFailureNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysCallAbnormalDisconnect = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 15)
)
ciscoCTXSysCallAbnormalDisconnect.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxResourceDeviceType"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxNotifyMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysCallAbnormalDisconnect.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysCallAbnormalDisconnect.setDescription("This notification will be sent when there is an abnormal call disconnect. The call disconnect reason will be detailed in ctxNotifyMessage. ctxCallFailureNotifyEnable controls whether this notification is sent or not.")

ciscoCTXSysErrorHistoryEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 0, 16)
)
ciscoCTXSysErrorHistoryEvent.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorKey"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorSeverity"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorAppName"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorAlarmId"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorAttrValStr"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ctxErrorMessage"))
)
if mibBuilder.loadTexts:
    ciscoCTXSysErrorHistoryEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCTXSysErrorHistoryEvent.setDescription("This notification is sent when a new ctxErrorHistoryEntry is created. If the event being logged does not have an organization name, this varbind entry will be an empty string value. ctxErrorHistoryEventNotifyEnable controls whether this notification is sent or not.")


# Notifications groups

ciscoTelepresenceExchangeSystemMIBNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 2, 6)
)
ciscoTelepresenceExchangeSystemMIBNotifyGroup.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysAdminServersStatusChg"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysDatabaseServersStatusChg"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysCallEnginesStatusChg"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysResourceStatusChg"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysSystemConfigStatusChg"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysSystemBackupStatusChg"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysLicenseFailure"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysUserAuthFailure"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysClusterNodeDown"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysResourceDown"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysCallSetupFailure"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysErrorHistoryEvent"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysCallAbnormalDisconnect"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysResourceAllocFailure"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysClusterNodeUp"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoCTXSysResourceUp"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBNotifyGroup.setDescription("CTX System trap/notifications.")


# Agent capabilities


# Module compliance

ciscoTelepresenceExchangeSystemMIBModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 758, 7, 1, 1)
)
ciscoTelepresenceExchangeSystemMIBModuleCompliance.setObjects(
      *(("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoTelepresenceExchangeSystemMIBStatusGroup"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoTelepresenceExchangeSystemMIBConfigGroup"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoTelepresenceExchangeSystemMIBNotifyGroup"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup"),
        ("CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB", "ciscoTelePresenceExchangeSystemMIBStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemMIBModuleCompliance.setDescription("The compliance statement for entities which implement the Cisco Telepresence Exchange MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB",
    **{"CtxKeyId": CtxKeyId,
       "CtxIndex": CtxIndex,
       "CtxPorts": CtxPorts,
       "CtxClusterNodeTypes": CtxClusterNodeTypes,
       "CtxHealthStates": CtxHealthStates,
       "CtxResourceOperState": CtxResourceOperState,
       "CtxSIPProtocolType": CtxSIPProtocolType,
       "CtxResourceType": CtxResourceType,
       "ciscoTelepresenceExchangeSystemMIB": ciscoTelepresenceExchangeSystemMIB,
       "ciscoTelepresenceExchangeSystemMIBNotifs": ciscoTelepresenceExchangeSystemMIBNotifs,
       "ciscoCTXSysAdminServersStatusChg": ciscoCTXSysAdminServersStatusChg,
       "ciscoCTXSysDatabaseServersStatusChg": ciscoCTXSysDatabaseServersStatusChg,
       "ciscoCTXSysCallEnginesStatusChg": ciscoCTXSysCallEnginesStatusChg,
       "ciscoCTXSysResourceStatusChg": ciscoCTXSysResourceStatusChg,
       "ciscoCTXSysSystemConfigStatusChg": ciscoCTXSysSystemConfigStatusChg,
       "ciscoCTXSysSystemBackupStatusChg": ciscoCTXSysSystemBackupStatusChg,
       "ciscoCTXSysLicenseFailure": ciscoCTXSysLicenseFailure,
       "ciscoCTXSysUserAuthFailure": ciscoCTXSysUserAuthFailure,
       "ciscoCTXSysClusterNodeDown": ciscoCTXSysClusterNodeDown,
       "ciscoCTXSysClusterNodeUp": ciscoCTXSysClusterNodeUp,
       "ciscoCTXSysResourceDown": ciscoCTXSysResourceDown,
       "ciscoCTXSysResourceUp": ciscoCTXSysResourceUp,
       "ciscoCTXSysResourceAllocFailure": ciscoCTXSysResourceAllocFailure,
       "ciscoCTXSysCallSetupFailure": ciscoCTXSysCallSetupFailure,
       "ciscoCTXSysCallAbnormalDisconnect": ciscoCTXSysCallAbnormalDisconnect,
       "ciscoCTXSysErrorHistoryEvent": ciscoCTXSysErrorHistoryEvent,
       "ciscoTelepresenceExchangeSystemMIBObjects": ciscoTelepresenceExchangeSystemMIBObjects,
       "ctxConfigObjects": ctxConfigObjects,
       "ctxServiceProviderTable": ctxServiceProviderTable,
       "ctxServiceProviderEntry": ctxServiceProviderEntry,
       "ctxServiceProviderIndex": ctxServiceProviderIndex,
       "ctxServiceProviderKey": ctxServiceProviderKey,
       "ctxServiceProviderName": ctxServiceProviderName,
       "ctxServiceProviderDescr": ctxServiceProviderDescr,
       "ctxServiceProviderHDNumber": ctxServiceProviderHDNumber,
       "ctxRegionTable": ctxRegionTable,
       "ctxRegionEntry": ctxRegionEntry,
       "ctxRegionIndex": ctxRegionIndex,
       "ctxRegionKey": ctxRegionKey,
       "ctxRegionName": ctxRegionName,
       "ctxRegionDescr": ctxRegionDescr,
       "ctxRegionServiceProviderKeyRef1": ctxRegionServiceProviderKeyRef1,
       "ctxOrganizationTable": ctxOrganizationTable,
       "ctxOrganizationEntry": ctxOrganizationEntry,
       "ctxOrganizationIndex": ctxOrganizationIndex,
       "ctxOrganizationKey": ctxOrganizationKey,
       "ctxOrganizationName": ctxOrganizationName,
       "ctxOrganizationDescr": ctxOrganizationDescr,
       "ctxOrganizationMaxPorts": ctxOrganizationMaxPorts,
       "ctxOrganizationDirectDial": ctxOrganizationDirectDial,
       "ctxOrganizationServiceProviderKeyRef1": ctxOrganizationServiceProviderKeyRef1,
       "ctxResourceObjects": ctxResourceObjects,
       "ctxResourceTable": ctxResourceTable,
       "ctxResourceEntry": ctxResourceEntry,
       "ctxResourceIndex": ctxResourceIndex,
       "ctxResourceKey": ctxResourceKey,
       "ctxResourceName": ctxResourceName,
       "ctxResourceDescr": ctxResourceDescr,
       "ctxResourceMgmtIPType": ctxResourceMgmtIPType,
       "ctxResourceMgmtIPAddr": ctxResourceMgmtIPAddr,
       "ctxResourceDeviceType": ctxResourceDeviceType,
       "ctxResourceRegionKeyRef1": ctxResourceRegionKeyRef1,
       "ctxSipConfigTable": ctxSipConfigTable,
       "ctxSipConfigEntry": ctxSipConfigEntry,
       "ctxSipIpType": ctxSipIpType,
       "ctxSipIpAddr": ctxSipIpAddr,
       "ctxSipPort": ctxSipPort,
       "ctxSipTransportProto": ctxSipTransportProto,
       "ctxMediaCapacityConfigTable": ctxMediaCapacityConfigTable,
       "ctxMediaCapacityConfigEntry": ctxMediaCapacityConfigEntry,
       "ctxMediaCapacityMaxPorts": ctxMediaCapacityMaxPorts,
       "ctxMediaCapacityLargeMeeting": ctxMediaCapacityLargeMeeting,
       "ctxMeetingConfigTable": ctxMeetingConfigTable,
       "ctxMeetingConfigEntry": ctxMeetingConfigEntry,
       "ctxMeetingConfigStaticMinId": ctxMeetingConfigStaticMinId,
       "ctxMeetingConfigStaticMaxId": ctxMeetingConfigStaticMaxId,
       "ctxMeetingConfigInterOpMinId": ctxMeetingConfigInterOpMinId,
       "ctxMeetingConfigInterOpMaxId": ctxMeetingConfigInterOpMaxId,
       "ctxClusterNodeTable": ctxClusterNodeTable,
       "ctxClusterNodeEntry": ctxClusterNodeEntry,
       "ctxClusterNodeIndex": ctxClusterNodeIndex,
       "ctxClusterNodeKey": ctxClusterNodeKey,
       "ctxClusterNodeName": ctxClusterNodeName,
       "ctxClusterNodeHostName": ctxClusterNodeHostName,
       "ctxClusterNodeIPType": ctxClusterNodeIPType,
       "ctxClusterNodeIPAddr": ctxClusterNodeIPAddr,
       "ctxClusterNodeClusterName": ctxClusterNodeClusterName,
       "ctxClusterNodeType": ctxClusterNodeType,
       "ctxClusterNodeOperState": ctxClusterNodeOperState,
       "ctxSystemStatusObjects": ctxSystemStatusObjects,
       "ctxAdminServersStatus": ctxAdminServersStatus,
       "ctxCallEnginesStatus": ctxCallEnginesStatus,
       "ctxDatabaseServersStatus": ctxDatabaseServersStatus,
       "ctxResourceStatus": ctxResourceStatus,
       "ctxSystemConfigStatus": ctxSystemConfigStatus,
       "ctxSystemBackupStatus": ctxSystemBackupStatus,
       "ctxStatisticsObjects": ctxStatisticsObjects,
       "ctxResourceStatsTable": ctxResourceStatsTable,
       "ctxResourceStatsEntry": ctxResourceStatsEntry,
       "ctxResourceOperState": ctxResourceOperState,
       "ctxResourceUnavailTrans": ctxResourceUnavailTrans,
       "ctxResourceUnavailDuration": ctxResourceUnavailDuration,
       "ctxResourceCallSetupFailures": ctxResourceCallSetupFailures,
       "ctxAllocStatsTable": ctxAllocStatsTable,
       "ctxAllocStatsEntry": ctxAllocStatsEntry,
       "ctxAllocActivePorts": ctxAllocActivePorts,
       "ctxAllocAvailPorts": ctxAllocAvailPorts,
       "ctxAllocFailures": ctxAllocFailures,
       "ctxAllocOutOfPorts": ctxAllocOutOfPorts,
       "ctxRegionStatsTable": ctxRegionStatsTable,
       "ctxRegionStatsEntry": ctxRegionStatsEntry,
       "ctxRegionCallSetupFailures": ctxRegionCallSetupFailures,
       "ctxAllocPoolActivePorts": ctxAllocPoolActivePorts,
       "ctxAllocPoolAvailPorts": ctxAllocPoolAvailPorts,
       "ctxAllocPoolAllocFailures": ctxAllocPoolAllocFailures,
       "ctxAllocPoolAllocOutOfPorts": ctxAllocPoolAllocOutOfPorts,
       "ctxAllocPeakHistory": ctxAllocPeakHistory,
       "ctxPeakHistMaxIntervals": ctxPeakHistMaxIntervals,
       "ctxPeakHistIntTime": ctxPeakHistIntTime,
       "ctxPeakHistAllocTable": ctxPeakHistAllocTable,
       "ctxPeakHistAllocEntry": ctxPeakHistAllocEntry,
       "ctxPeakHistAllocIntIndex": ctxPeakHistAllocIntIndex,
       "ctxPeakHistAllocTS": ctxPeakHistAllocTS,
       "ctxPeakHistAllocPorts": ctxPeakHistAllocPorts,
       "ctxPeakHistAllocPoolTable": ctxPeakHistAllocPoolTable,
       "ctxPeakHistAllocPoolEntry": ctxPeakHistAllocPoolEntry,
       "ctxPeakHistAllocPoolIntIndex": ctxPeakHistAllocPoolIntIndex,
       "ctxPeakHistAllocPoolTS": ctxPeakHistAllocPoolTS,
       "ctxPeakHistAllocPoolPorts": ctxPeakHistAllocPoolPorts,
       "ctxEventHistory": ctxEventHistory,
       "ctxErrorHistoryTableSize": ctxErrorHistoryTableSize,
       "ctxErrorHistoryMaxSeverity": ctxErrorHistoryMaxSeverity,
       "ctxErrorHistoryLastIndex": ctxErrorHistoryLastIndex,
       "ctxErrorHistoryTable": ctxErrorHistoryTable,
       "ctxErrorHistoryEntry": ctxErrorHistoryEntry,
       "ctxErrorIndex": ctxErrorIndex,
       "ctxErrorKey": ctxErrorKey,
       "ctxErrorTimeStamp": ctxErrorTimeStamp,
       "ctxErrorSeverity": ctxErrorSeverity,
       "ctxErrorAppName": ctxErrorAppName,
       "ctxErrorAlarmId": ctxErrorAlarmId,
       "ctxErrorAttrValStr": ctxErrorAttrValStr,
       "ctxErrorMessage": ctxErrorMessage,
       "ctxNotifyObjects": ctxNotifyObjects,
       "ctxNotifyMessage": ctxNotifyMessage,
       "ctxNotifyConfigObjects": ctxNotifyConfigObjects,
       "ctxStatusChangeNotifyEnable": ctxStatusChangeNotifyEnable,
       "ctxLicenseAlarmNotifyEnable": ctxLicenseAlarmNotifyEnable,
       "ctxAuthFailureNotifyEnable": ctxAuthFailureNotifyEnable,
       "ctxClusterNodeAlarmNotifyEnable": ctxClusterNodeAlarmNotifyEnable,
       "ctxResourceAlarmNotifyEnable": ctxResourceAlarmNotifyEnable,
       "ctxCallFailureNotifyEnable": ctxCallFailureNotifyEnable,
       "ctxErrorHistoryEventNotifyEnable": ctxErrorHistoryEventNotifyEnable,
       "ciscoTelepresenceExchangeSystemMIBConform": ciscoTelepresenceExchangeSystemMIBConform,
       "ciscoTelepresenceExchangeSystemMIBCompliances": ciscoTelepresenceExchangeSystemMIBCompliances,
       "ciscoTelepresenceExchangeSystemMIBModuleCompliance": ciscoTelepresenceExchangeSystemMIBModuleCompliance,
       "ciscoTelepresenceExchangeSystemMIBGroups": ciscoTelepresenceExchangeSystemMIBGroups,
       "ciscoTelepresenceExchangeSystemMIBStatusGroup": ciscoTelepresenceExchangeSystemMIBStatusGroup,
       "ciscoTelepresenceExchangeSystemMIBConfigGroup": ciscoTelepresenceExchangeSystemMIBConfigGroup,
       "ciscoTelePresenceExchangeSystemMIBStatsGroup": ciscoTelePresenceExchangeSystemMIBStatsGroup,
       "ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup": ciscoTelepresenceExchangeSystemMIBNotfyObjectsGroup,
       "ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup": ciscoTelepresenceExchangeSystemMIBErrorHistoryGroup,
       "ciscoTelepresenceExchangeSystemMIBNotifyGroup": ciscoTelepresenceExchangeSystemMIBNotifyGroup}
)
