# SNMP MIB module (CISCO-ENHANCED-SLB-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENHANCED-SLB-MIB.my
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

(SlbUrlString,) = mibBuilder.importSymbols(
    "CISCO-SLB-EXT-MIB",
    "SlbUrlString")

(CiscoProbeHealthMonState,
 cslbxProbeName) = mibBuilder.importSymbols(
    "CISCO-SLB-HEALTH-MON-MIB",
    "CiscoProbeHealthMonState",
    "cslbxProbeName")

(SlbRealServerState,
 SlbServerString,
 slbEntity,
 slbServerFarmName) = mibBuilder.importSymbols(
    "CISCO-SLB-MIB",
    "SlbRealServerState",
    "SlbServerString",
    "slbEntity",
    "slbServerFarmName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoHTTPResponseStatusCode,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoHTTPResponseStatusCode")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoEnhancedSlbMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470)
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIB.setRevisions(
        ("2012-12-03 00:00",
         "2012-04-09 00:00",
         "2009-09-19 00:00",
         "2008-05-21 00:00",
         "2008-03-12 00:00",
         "2006-03-31 00:00",
         "2006-02-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIB.setLastUpdated("201212030000Z")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIB.setDescription("The MIB for managing Server Load Balancing Manager(s), and products supporting Server Load Balancing(SLB) features. This MIB extends the tables(as appropriate) that are defined in CISCO-SLB-MIB and CISCO-SLB-EXT-MIB. Some of the functionalities supported are: * Real Server Configuration with real server identified by a name * Real Server configuration in a Server Farm. * Health Probe Configuration in a real server. * Sticky Configuration for HTTP Header, HTTP Cookie and Client IP Address, SSL(Secure Socket Layer). Acronyms and terminology: SLB : Server Load Balancing When a client initiates a connection to virtual server, the system load balances the connection to the chosen real server based on the user configuration. SLB is important for Scaling of Web Services and for traditional serverices such as DNS, FTP etc. Server Farm : Contains cluster of Real Server Virtual Server : Group of Real Servers RServer : RServers are physical devices that do not belong to any server farm. Real Server : Real Servers are physical devices assigned to a server farms. Real servers provide services that are load balanced. Health Probe : The mechanisms to monitor the health of real servers. sticky ConnectIons : Sticky connections limit traffic to the individual real servers by allowing multiple connections from the same client to stick (or attach) to the same real server using source IP addresses, source IP subnets, cookies, and the secure socket layer (SSL) or by redirecting these connections using Hypertext Transfer Protocol (HTTP) redirect messages. Sticky connection feature also permits coupling of the services that are handled by more than one virtual server. cookie : A cookie is a small data structure used by a server to deliver data to a Web client and request that the client store the information. In certain applications, the client returns the information to the server to maintain the state between the client and the server. BuddyGroup : Contains buddy group name of real server.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoRserverAdminStatus(TextualConvention, Integer32):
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
        *(("inService", 1),
          ("outOfService", 2),
          ("inServiceStandby", 3))
    )

    if mibBuilder.loadTexts:
        description = "This is the textual convention for administrative status of the real server. The possible value(s) are : 'inService' : Places the real server into service state. 'outOfService' : Places the real server out of service. 'inserviceStandby' : Places the real server into standby state."


class SlbRserverLocalityState(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("local", 2),
          ("remote", 3))
    )

    if mibBuilder.loadTexts:
        description = "This is the textual convention for locality status of the real server. The possible value(s) are : 'unknown' : The locality of the real server is not known. 'local' : The locality of the real server is local. 'remote' : The locality of the real server is remote. state."


# MIB Managed Objects in the order of their OIDs

_CiscoEnhancedSlbMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEnhancedSlbMIBNotifs = _CiscoEnhancedSlbMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0)
)
_CiscoEnhancedSlbMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEnhancedSlbMIBObjects = _CiscoEnhancedSlbMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1)
)
_CesRealServer_ObjectIdentity = ObjectIdentity
cesRealServer = _CesRealServer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1)
)
_CesRserverTable_Object = MibTable
cesRserverTable = _CesRserverTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cesRserverTable.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverTable.setDescription("A table of real servers. A real server is identified by a name.")
_CesRserverEntry_Object = MibTableRow
cesRserverEntry = _CesRserverEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1)
)
cesRserverEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesRserverName"),
)
if mibBuilder.loadTexts:
    cesRserverEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverEntry.setDescription("An entry in real server table. Each entry refers to real server and contains real server IP Address, maximum connections supported, minimum connections supported, redirect code, redirect port etc. The 'slbEntity' is used in identifying the module in which configuration is applied.")


class _CesRserverName_Type(SnmpAdminString):
    """Custom type cesRserverName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CesRserverName_Type.__name__ = "SnmpAdminString"
_CesRserverName_Object = MibTableColumn
cesRserverName = _CesRserverName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 1),
    _CesRserverName_Type()
)
cesRserverName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cesRserverName.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverName.setDescription("This object identifies the name(unique identifier) of the real server.")


class _CesRserverType_Type(Integer32):
    """Custom type cesRserverType based on Integer32"""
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


_CesRserverType_Type.__name__ = "Integer32"
_CesRserverType_Object = MibTableColumn
cesRserverType = _CesRserverType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 2),
    _CesRserverType_Type()
)
cesRserverType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverType.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverType.setDescription("The type of the real server. The possible values are : redirect(1): Specifies that this real server is just used for redirecting traffic to new virtual server equivalent pointed to by the redirection string (cesRserverRedirectRelocationStr). host (2): Specifies typical server offering services. The real server type redirect(1) implies that the following objects are applicable for a real server entry: cesRserverRedirectRelocationStr. cesRserverRedirectCode. cesRserverRedirectPort. This means that only the above objects will be used to create the real server entry, and all other objects will be ignored during row creation. The real server type host(2) implies that the following objects are applicable for a real server entry: cesRserverIpAddressType cesRserverIpAddress This means that only the above objects will be used to create the real server entry, and all other objects will be ignored during row creation. This object cannot be changed when the cesRserverRowStatus value is 'active'.")
_CesRserverIpAddressType_Type = InetAddressType
_CesRserverIpAddressType_Object = MibTableColumn
cesRserverIpAddressType = _CesRserverIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 3),
    _CesRserverIpAddressType_Type()
)
cesRserverIpAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverIpAddressType.setDescription("The type of the internet Address configured in 'cesRserverIpAddress'. This object is applicable only for cesRserverType value 'host'.")


class _CesRserverIpAddress_Type(InetAddress):
    """Custom type cesRserverIpAddress based on InetAddress"""
    defaultValue = OctetString("")


_CesRserverIpAddress_Type.__name__ = "InetAddress"
_CesRserverIpAddress_Object = MibTableColumn
cesRserverIpAddress = _CesRserverIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 4),
    _CesRserverIpAddress_Type()
)
cesRserverIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverIpAddress.setDescription("This object specifies the internet address of real server. This object is applicable only for cesRserverType value 'host'. This object contains zero length octet string for cesRserverType value other than 'host'.")


class _CesRserverDescription_Type(SnmpAdminString):
    """Custom type cesRserverDescription based on SnmpAdminString"""
    defaultValue = OctetString("")


_CesRserverDescription_Type.__name__ = "SnmpAdminString"
_CesRserverDescription_Object = MibTableColumn
cesRserverDescription = _CesRserverDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 5),
    _CesRserverDescription_Type()
)
cesRserverDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverDescription.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverDescription.setDescription("This object is used for configuring the description of the real server.")


class _CesRserverMaxConns_Type(Unsigned32):
    """Custom type cesRserverMaxConns based on Unsigned32"""
    defaultValue = 4294967295


_CesRserverMaxConns_Type.__name__ = "Unsigned32"
_CesRserverMaxConns_Object = MibTableColumn
cesRserverMaxConns = _CesRserverMaxConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 6),
    _CesRserverMaxConns_Type()
)
cesRserverMaxConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverMaxConns.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverMaxConns.setDescription("This object is used for configuring the maximum number of concurrent active connections this real server can handle.")


class _CesRserverMinConns_Type(Unsigned32):
    """Custom type cesRserverMinConns based on Unsigned32"""
    defaultValue = 4294967295


_CesRserverMinConns_Type.__name__ = "Unsigned32"
_CesRserverMinConns_Object = MibTableColumn
cesRserverMinConns = _CesRserverMinConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 7),
    _CesRserverMinConns_Type()
)
cesRserverMinConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverMinConns.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverMinConns.setDescription("This object is used for configuring the minimum number of concurrent active connections this real server can handle. The value for this object must to be less than or equal to value specified in cesRserverMaxConns object.")


class _CesRserverAdminWeight_Type(Unsigned32):
    """Custom type cesRserverAdminWeight based on Unsigned32"""
    defaultValue = 8

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesRserverAdminWeight_Type.__name__ = "Unsigned32"
_CesRserverAdminWeight_Object = MibTableColumn
cesRserverAdminWeight = _CesRserverAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 8),
    _CesRserverAdminWeight_Type()
)
cesRserverAdminWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverAdminWeight.setDescription("The user configured weight of the real server for the load-balancing algorithms. This is applicable only in case of weighted Round Robin Predictor algorithms (SlbPredictor values: 'roundRobin', 'leastConns'). A weight of zero indicates that no new connections will be assigned to this real server. Higher weight values indicate to the load-balancing algorithms a higher availability of this real server to accept more work. This object is applicable only for cesRserverType value 'host'.")


class _CesRserverRedirectRelocationStr_Type(SlbUrlString):
    """Custom type cesRserverRedirectRelocationStr based on SlbUrlString"""
    defaultValue = OctetString("")


_CesRserverRedirectRelocationStr_Type.__name__ = "SlbUrlString"
_CesRserverRedirectRelocationStr_Object = MibTableColumn
cesRserverRedirectRelocationStr = _CesRserverRedirectRelocationStr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 9),
    _CesRserverRedirectRelocationStr_Type()
)
cesRserverRedirectRelocationStr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverRedirectRelocationStr.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverRedirectRelocationStr.setDescription("The relocation URL string used for redirection. This value is sent in the reply of the Redirect Server. This object is applicable only for cesRserverType value 'redirect'.")


class _CesRserverRedirectCode_Type(CiscoHTTPResponseStatusCode):
    """Custom type cesRserverRedirectCode based on CiscoHTTPResponseStatusCode"""
    defaultValue = 302

    subtypeSpec = CiscoHTTPResponseStatusCode.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(300, 399),
    )


_CesRserverRedirectCode_Type.__name__ = "CiscoHTTPResponseStatusCode"
_CesRserverRedirectCode_Object = MibTableColumn
cesRserverRedirectCode = _CesRserverRedirectCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 10),
    _CesRserverRedirectCode_Type()
)
cesRserverRedirectCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverRedirectCode.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverRedirectCode.setReference("RFC 2616 Section 6.1.1 Status Code and Reason Phrase. RFC 2616 Section 10.3 Redirection 3xxx.")
if mibBuilder.loadTexts:
    cesRserverRedirectCode.setDescription("The HTTP response code sent in the reply by the redirect server. meaning of few Redirect Codes: 301 : If page is permanently moved. The requested resource has been assigned a new permanent URL. 302 : The requested resource resides temporarily under a different URL. This object is applicable only for cesRserverType value 'redirect'.")
_CesRserverRedirectPort_Type = InetPortNumber
_CesRserverRedirectPort_Object = MibTableColumn
cesRserverRedirectPort = _CesRserverRedirectPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 11),
    _CesRserverRedirectPort_Type()
)
cesRserverRedirectPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverRedirectPort.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverRedirectPort.setDescription("The TCP or UDP port of redirect server. This is used for redirecting the URL string identified by 'cesRserverRedirectRelocationStr'. This object is applicable only for cesRserverType = 'redirect'.")


class _CesRserverAdminStatus_Type(CiscoRserverAdminStatus):
    """Custom type cesRserverAdminStatus based on CiscoRserverAdminStatus"""
    defaultValue = 2


_CesRserverAdminStatus_Type.__name__ = "CiscoRserverAdminStatus"
_CesRserverAdminStatus_Object = MibTableColumn
cesRserverAdminStatus = _CesRserverAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 12),
    _CesRserverAdminStatus_Type()
)
cesRserverAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverAdminStatus.setDescription("This is used for setting the administrative status of the Real server. If set to 'inService', the real server is placed into service. If set to 'outOfService' the real server is taken out of service.")
_CesRserverOperStatus_Type = SlbRealServerState
_CesRserverOperStatus_Object = MibTableColumn
cesRserverOperStatus = _CesRserverOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 13),
    _CesRserverOperStatus_Type()
)
cesRserverOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverOperStatus.setDescription("This object provides the current state of the real server.")
_CesRserverStatechangeDescr_Type = SnmpAdminString
_CesRserverStatechangeDescr_Object = MibTableColumn
cesRserverStatechangeDescr = _CesRserverStatechangeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 14),
    _CesRserverStatechangeDescr_Type()
)
cesRserverStatechangeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverStatechangeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverStatechangeDescr.setDescription("This object contains the descriptive text qualifying the reason for the value in cesRserverOperStatus. Examples: ARP failure Health probe failed.")


class _CesRserverStorageType_Type(StorageType):
    """Custom type cesRserverStorageType based on StorageType"""
    defaultValue = 3


_CesRserverStorageType_Type.__name__ = "StorageType"
_CesRserverStorageType_Object = MibTableColumn
cesRserverStorageType = _CesRserverStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 15),
    _CesRserverStorageType_Type()
)
cesRserverStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverStorageType.setDescription("The storage type for this conceptual row.")
_CesRserverRowStatus_Type = RowStatus
_CesRserverRowStatus_Object = MibTableColumn
cesRserverRowStatus = _CesRserverRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 16),
    _CesRserverRowStatus_Type()
)
cesRserverRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverRowStatus.setDescription("The object is used for adding/deleting entries in the table. An entry MUST NOT exist in the active state unless all objects in the entry have an appropriate value, as described in the description clause for each writeable object. This object may be modified if the associated instance of this object is equal to active(1), notInService(2), or notReady(3). All other writeable objects may be modified if the associated instance of this object is equal to notInService(2) or notReady(3). This object may not be set to 'destroy' if the real server identified by cesRserverName is referenced and being used in other tables.")
_CesRserverTotalConns_Type = Counter64
_CesRserverTotalConns_Object = MibTableColumn
cesRserverTotalConns = _CesRserverTotalConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 17),
    _CesRserverTotalConns_Type()
)
cesRserverTotalConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverTotalConns.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverTotalConns.setUnits("connections")
if mibBuilder.loadTexts:
    cesRserverTotalConns.setDescription("The total number of connections loadbalanced to this real server.")
_CesRserverFailedConns_Type = Counter64
_CesRserverFailedConns_Object = MibTableColumn
cesRserverFailedConns = _CesRserverFailedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 18),
    _CesRserverFailedConns_Type()
)
cesRserverFailedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverFailedConns.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverFailedConns.setUnits("connections")
if mibBuilder.loadTexts:
    cesRserverFailedConns.setDescription("The total number of failed attempts to establish a connection to the real server.")
_CesRserverCurrConns_Type = Counter64
_CesRserverCurrConns_Object = MibTableColumn
cesRserverCurrConns = _CesRserverCurrConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 19),
    _CesRserverCurrConns_Type()
)
cesRserverCurrConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverCurrConns.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverCurrConns.setUnits("connections")
if mibBuilder.loadTexts:
    cesRserverCurrConns.setDescription("The total number of active connections loadbalanced to this real server.")


class _CesRserverLocality_Type(SlbRserverLocalityState):
    """Custom type cesRserverLocality based on SlbRserverLocalityState"""
    defaultValue = 1


_CesRserverLocality_Type.__name__ = "SlbRserverLocalityState"
_CesRserverLocality_Object = MibTableColumn
cesRserverLocality = _CesRserverLocality_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 1, 1, 20),
    _CesRserverLocality_Type()
)
cesRserverLocality.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverLocality.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverLocality.setDescription("This object indicates the current locality state of the real server.")
_CesRserverProbeTable_Object = MibTable
cesRserverProbeTable = _CesRserverProbeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cesRserverProbeTable.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeTable.setDescription("The Rserver health probe table. This table contains list of health probes configured in a Rserver.")
_CesRserverProbeEntry_Object = MibTableRow
cesRserverProbeEntry = _CesRserverProbeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1)
)
cesRserverProbeEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesRserverName"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesRserverProbeName"),
)
if mibBuilder.loadTexts:
    cesRserverProbeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeEntry.setDescription("An entry in Rserver probe table. Each entry is for a health probe configured in a Rserver. There can be multiple health probes configured in a Rserver. The 'slbEntity' is used in identifying the module in which configuration is applied. The 'cesRserverName' identifies the Rserver in which probe is configured.")
_CesRserverProbeName_Type = SlbServerString
_CesRserverProbeName_Object = MibTableColumn
cesRserverProbeName = _CesRserverProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 1),
    _CesRserverProbeName_Type()
)
cesRserverProbeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cesRserverProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeName.setReference("cslbxProbeCfgTable defined in CISCO-SLB-HEALTH-MON-MIB")
if mibBuilder.loadTexts:
    cesRserverProbeName.setDescription("The name of the health probe configured in a Rserver. This value must correspond to an entry in cslbxProbeCfgTable.")


class _CesRserverProbeStorageType_Type(StorageType):
    """Custom type cesRserverProbeStorageType based on StorageType"""
    defaultValue = 3


_CesRserverProbeStorageType_Type.__name__ = "StorageType"
_CesRserverProbeStorageType_Object = MibTableColumn
cesRserverProbeStorageType = _CesRserverProbeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 2),
    _CesRserverProbeStorageType_Type()
)
cesRserverProbeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverProbeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeStorageType.setDescription("The storage type for this conceptual row.")
_CesRserverProbeRowStatus_Type = RowStatus
_CesRserverProbeRowStatus_Object = MibTableColumn
cesRserverProbeRowStatus = _CesRserverProbeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 3),
    _CesRserverProbeRowStatus_Type()
)
cesRserverProbeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRserverProbeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeRowStatus.setDescription("The object is used for adding/deleting entries from this table.")
_CesRserverProbesPassed_Type = Counter32
_CesRserverProbesPassed_Object = MibTableColumn
cesRserverProbesPassed = _CesRserverProbesPassed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 4),
    _CesRserverProbesPassed_Type()
)
cesRserverProbesPassed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverProbesPassed.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbesPassed.setDescription("This object contains the number of probes passed for this Rserver. The probe is identified as pass if the Rserver returns a valid response.")
_CesRserverProbesFailed_Type = Counter32
_CesRserverProbesFailed_Object = MibTableColumn
cesRserverProbesFailed = _CesRserverProbesFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 5),
    _CesRserverProbesFailed_Type()
)
cesRserverProbesFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverProbesFailed.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbesFailed.setDescription("This object contains the number of probes failed for this Rserver. The probe is identified as failed if the Rserver fails to provide a valid response for a specified number of retries.")


class _CesRserverProbeHealthMonState_Type(CiscoProbeHealthMonState):
    """Custom type cesRserverProbeHealthMonState based on CiscoProbeHealthMonState"""
    defaultValue = 3


_CesRserverProbeHealthMonState_Type.__name__ = "CiscoProbeHealthMonState"
_CesRserverProbeHealthMonState_Object = MibTableColumn
cesRserverProbeHealthMonState = _CesRserverProbeHealthMonState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 6),
    _CesRserverProbeHealthMonState_Type()
)
cesRserverProbeHealthMonState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverProbeHealthMonState.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeHealthMonState.setDescription("This object contains the health monitor state of the probe for this Rserver.")
_CesRserverProbeLastProbeTime_Type = DateAndTime
_CesRserverProbeLastProbeTime_Object = MibTableColumn
cesRserverProbeLastProbeTime = _CesRserverProbeLastProbeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 7),
    _CesRserverProbeLastProbeTime_Type()
)
cesRserverProbeLastProbeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverProbeLastProbeTime.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeLastProbeTime.setDescription("This object indicates the date and time of the last probe.")
_CesRserverProbeLastActiveTime_Type = DateAndTime
_CesRserverProbeLastActiveTime_Object = MibTableColumn
cesRserverProbeLastActiveTime = _CesRserverProbeLastActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 8),
    _CesRserverProbeLastActiveTime_Type()
)
cesRserverProbeLastActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverProbeLastActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeLastActiveTime.setDescription("This object indicates the last date and time that the probe's state transitioned to 'active'")
_CesRserverProbeLastFailedTime_Type = DateAndTime
_CesRserverProbeLastFailedTime_Object = MibTableColumn
cesRserverProbeLastFailedTime = _CesRserverProbeLastFailedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 2, 1, 9),
    _CesRserverProbeLastFailedTime_Type()
)
cesRserverProbeLastFailedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesRserverProbeLastFailedTime.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeLastFailedTime.setDescription("This object indicates the last date and time that the probe's state transitioned to 'failed'")
_CesServerFarmRserverTable_Object = MibTable
cesServerFarmRserverTable = _CesServerFarmRserverTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cesServerFarmRserverTable.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverTable.setDescription("A table of real servers configured in a server farm. This table is used for configuring real server (cesRserverName) in a server farm(slbServerFarmName) and configuring attributes of real server specific to a server farm. The real server identified by 'cesRserverName' should have been configured prior to creating of an entry in this table. The probes configured for the real server identifeid by 'cesRserverName' will be inherited by the server farm.")
_CesServerFarmRserverEntry_Object = MibTableRow
cesServerFarmRserverEntry = _CesServerFarmRserverEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1)
)
cesServerFarmRserverEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-MIB", "slbServerFarmName"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesRserverName"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverPort"),
)
if mibBuilder.loadTexts:
    cesServerFarmRserverEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverEntry.setDescription("Information about a real server in a system. Each entry refers to real server and contains information such as real server IP Address, maximum connections supported, minimum connections supported etc. The 'slbEntity' refers to the module in which this configuration is applied. The 'cesRserverName' refers to the Real Server. The 'slbServerFarmName' refers to the Server Farm.")
_CesServerFarmRserverPort_Type = InetPortNumber
_CesServerFarmRserverPort_Object = MibTableColumn
cesServerFarmRserverPort = _CesServerFarmRserverPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 1),
    _CesServerFarmRserverPort_Type()
)
cesServerFarmRserverPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cesServerFarmRserverPort.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverPort.setDescription("The port number of the real server. The value zero specifies that port number is not used in conjunction with real server IP Address.")


class _CesServerFarmRserverAdminWeight_Type(Unsigned32):
    """Custom type cesServerFarmRserverAdminWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesServerFarmRserverAdminWeight_Type.__name__ = "Unsigned32"
_CesServerFarmRserverAdminWeight_Object = MibTableColumn
cesServerFarmRserverAdminWeight = _CesServerFarmRserverAdminWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 2),
    _CesServerFarmRserverAdminWeight_Type()
)
cesServerFarmRserverAdminWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverAdminWeight.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverAdminWeight.setDescription("This object specifies user configured weight of the real server under the serverfarm for the load-balancing algorithms. If value is not specified, then the value specified in the object cesRserverAdminWeight is used.")


class _CesServerFarmRserverOperWeight_Type(Unsigned32):
    """Custom type cesServerFarmRserverOperWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesServerFarmRserverOperWeight_Type.__name__ = "Unsigned32"
_CesServerFarmRserverOperWeight_Object = MibTableColumn
cesServerFarmRserverOperWeight = _CesServerFarmRserverOperWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 3),
    _CesServerFarmRserverOperWeight_Type()
)
cesServerFarmRserverOperWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverOperWeight.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverOperWeight.setDescription("The actual operating weight of the real server used by the load-balancing algorithms. This can be adjusted dynamically by DFP/SASP. A weight of zero indicates that no new connections will be assigned to this real server. Higher weight values indicate to the load-balancing algorithms availability of this real server to accept more work.")
_CesServerFarmRserverMaxConns_Type = Unsigned32
_CesServerFarmRserverMaxConns_Object = MibTableColumn
cesServerFarmRserverMaxConns = _CesServerFarmRserverMaxConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 4),
    _CesServerFarmRserverMaxConns_Type()
)
cesServerFarmRserverMaxConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverMaxConns.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverMaxConns.setDescription("This object specfies the maximum number of connections that can be supported by the real server. If value is not specified, then the value specified in the object cesRserverMaxConns is used.")
_CesServerFarmRserverMinConns_Type = Unsigned32
_CesServerFarmRserverMinConns_Object = MibTableColumn
cesServerFarmRserverMinConns = _CesServerFarmRserverMinConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 5),
    _CesServerFarmRserverMinConns_Type()
)
cesServerFarmRserverMinConns.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverMinConns.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverMinConns.setDescription("This object specifies the minimum number of connections that needs to be supported by the real server. The value of this object must be less than or equal to value specified in cesServerFarmRserverMaxConns object. The value in this object is relevant only if the cesServerFarmMaxConns object is configured. If value is not specified, then the value specified in the object cesRserverMinConns is used.")
_CesServerFarmRserverAdminStatus_Type = CiscoRserverAdminStatus
_CesServerFarmRserverAdminStatus_Object = MibTableColumn
cesServerFarmRserverAdminStatus = _CesServerFarmRserverAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 6),
    _CesServerFarmRserverAdminStatus_Type()
)
cesServerFarmRserverAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverAdminStatus.setDescription("This is used for setting the administrative status of the Real server a server farm.")
_CesServerFarmRserverOperStatus_Type = SlbRealServerState
_CesServerFarmRserverOperStatus_Object = MibTableColumn
cesServerFarmRserverOperStatus = _CesServerFarmRserverOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 7),
    _CesServerFarmRserverOperStatus_Type()
)
cesServerFarmRserverOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesServerFarmRserverOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverOperStatus.setDescription("This object provides the current state of the real server in a server farm.")
_CesServerFarmRserverStateDescr_Type = SnmpAdminString
_CesServerFarmRserverStateDescr_Object = MibTableColumn
cesServerFarmRserverStateDescr = _CesServerFarmRserverStateDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 8),
    _CesServerFarmRserverStateDescr_Type()
)
cesServerFarmRserverStateDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesServerFarmRserverStateDescr.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverStateDescr.setDescription("This object contains the descriptive text qualifying the reason for the value in cesServerFarmRserverOperStatus. Examples: ARP failure Health probe failed.")


class _CesServerFarmRserverBackupName_Type(SnmpAdminString):
    """Custom type cesServerFarmRserverBackupName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CesServerFarmRserverBackupName_Type.__name__ = "SnmpAdminString"
_CesServerFarmRserverBackupName_Object = MibTableColumn
cesServerFarmRserverBackupName = _CesServerFarmRserverBackupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 9),
    _CesServerFarmRserverBackupName_Type()
)
cesServerFarmRserverBackupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverBackupName.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverBackupName.setDescription("This object specifies the backup real server. The value of this object cannot be same as the value specified in the INDEX cesRserverName. This value must correspond to an entry in cesRserverTable. The zero length value is not considered as a valid real server name.")


class _CesServerFarmRserverBackupPort_Type(InetPortNumber):
    """Custom type cesServerFarmRserverBackupPort based on InetPortNumber"""
    defaultValue = 0


_CesServerFarmRserverBackupPort_Type.__name__ = "InetPortNumber"
_CesServerFarmRserverBackupPort_Object = MibTableColumn
cesServerFarmRserverBackupPort = _CesServerFarmRserverBackupPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 10),
    _CesServerFarmRserverBackupPort_Type()
)
cesServerFarmRserverBackupPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverBackupPort.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverBackupPort.setDescription("This is the port number of the backup real server configured in 'cesServerFarmRserverBackupName'. This object can be configured only if the value specified in cesServerFarmRserverBackupName is valid. The value of this object is of signficance for the valid value of cesServerFarmRserverBackupName.")
_CesServerFarmRserverTotalConns_Type = Counter64
_CesServerFarmRserverTotalConns_Object = MibTableColumn
cesServerFarmRserverTotalConns = _CesServerFarmRserverTotalConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 11),
    _CesServerFarmRserverTotalConns_Type()
)
cesServerFarmRserverTotalConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesServerFarmRserverTotalConns.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverTotalConns.setDescription("The total number of connections loadbalanced to this real server.")
_CesServerFarmRserverFailedConns_Type = Counter64
_CesServerFarmRserverFailedConns_Object = MibTableColumn
cesServerFarmRserverFailedConns = _CesServerFarmRserverFailedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 12),
    _CesServerFarmRserverFailedConns_Type()
)
cesServerFarmRserverFailedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesServerFarmRserverFailedConns.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverFailedConns.setDescription("The number of failed connections after which the real server goes to Failed state. A failed connection is when a SYN timeouts or a RST is received from the real server.")
_CesServerFarmRserverDroppedConns_Type = Counter64
_CesServerFarmRserverDroppedConns_Object = MibTableColumn
cesServerFarmRserverDroppedConns = _CesServerFarmRserverDroppedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 13),
    _CesServerFarmRserverDroppedConns_Type()
)
cesServerFarmRserverDroppedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesServerFarmRserverDroppedConns.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverDroppedConns.setDescription("The total number of connections that were not connected to this server due to the current connection count being at the max number of allowed connections(cevServerFarmRserverMaxConns value) to this real server.")
_CesServerFarmRserverCurrentConns_Type = Counter64
_CesServerFarmRserverCurrentConns_Object = MibTableColumn
cesServerFarmRserverCurrentConns = _CesServerFarmRserverCurrentConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 14),
    _CesServerFarmRserverCurrentConns_Type()
)
cesServerFarmRserverCurrentConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesServerFarmRserverCurrentConns.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverCurrentConns.setDescription("The number of connections currently assigned to this real server. This object represents the connections that are still active.")


class _CesServerFarmRserverStorageType_Type(StorageType):
    """Custom type cesServerFarmRserverStorageType based on StorageType"""
    defaultValue = 3


_CesServerFarmRserverStorageType_Type.__name__ = "StorageType"
_CesServerFarmRserverStorageType_Object = MibTableColumn
cesServerFarmRserverStorageType = _CesServerFarmRserverStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 15),
    _CesServerFarmRserverStorageType_Type()
)
cesServerFarmRserverStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverStorageType.setDescription("The storage type for this conceptual row.")
_CesServerFarmRserverRowStatus_Type = RowStatus
_CesServerFarmRserverRowStatus_Object = MibTableColumn
cesServerFarmRserverRowStatus = _CesServerFarmRserverRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 16),
    _CesServerFarmRserverRowStatus_Type()
)
cesServerFarmRserverRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverRowStatus.setDescription("This object is used for adding/deleting entries in the table.")
_CesServerFarmRserverDescr_Type = SnmpAdminString
_CesServerFarmRserverDescr_Object = MibTableColumn
cesServerFarmRserverDescr = _CesServerFarmRserverDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 17),
    _CesServerFarmRserverDescr_Type()
)
cesServerFarmRserverDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverDescr.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverDescr.setDescription("This object contains the descriptive text qualifying the real server.")
_CesServerFarmRserverBuddyGroup_Type = SnmpAdminString
_CesServerFarmRserverBuddyGroup_Object = MibTableColumn
cesServerFarmRserverBuddyGroup = _CesServerFarmRserverBuddyGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 3, 1, 18),
    _CesServerFarmRserverBuddyGroup_Type()
)
cesServerFarmRserverBuddyGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesServerFarmRserverBuddyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmRserverBuddyGroup.setDescription("This object contains the buddy group of the real server.")
_CesRealServerProbeTable_Object = MibTable
cesRealServerProbeTable = _CesRealServerProbeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cesRealServerProbeTable.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerProbeTable.setDescription("The real server health probe table. This table can be used for configuring probes in a real server.")
_CesRealServerProbeEntry_Object = MibTableRow
cesRealServerProbeEntry = _CesRealServerProbeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 4, 1)
)
cesRealServerProbeEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
    (0, "CISCO-SLB-MIB", "slbServerFarmName"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesRserverName"),
    (0, "CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverPort"),
)
if mibBuilder.loadTexts:
    cesRealServerProbeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerProbeEntry.setDescription("An entry in real server probe table. An entry in the table is created when a probe is associated with a real server. An entry is deleted when a probe is dissociated with a real server. The 'slbEntity' is used in identifying the module in which configuration is applied. The 'cesRserverName' identifies the real server to which probe is configured. The 'cslbxProbeName' represents the probe associated with the real server. The 'cesServerFarmRserverPort' represents the port of the real server through which it is attached to the server farm.")


class _CesRealServerProbeStorageType_Type(StorageType):
    """Custom type cesRealServerProbeStorageType based on StorageType"""
    defaultValue = 3


_CesRealServerProbeStorageType_Type.__name__ = "StorageType"
_CesRealServerProbeStorageType_Object = MibTableColumn
cesRealServerProbeStorageType = _CesRealServerProbeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 4, 1, 1),
    _CesRealServerProbeStorageType_Type()
)
cesRealServerProbeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRealServerProbeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerProbeStorageType.setDescription("The storage type for this conceptual row.")
_CesRealServerProbeRowStatus_Type = RowStatus
_CesRealServerProbeRowStatus_Object = MibTableColumn
cesRealServerProbeRowStatus = _CesRealServerProbeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 1, 4, 1, 2),
    _CesRealServerProbeRowStatus_Type()
)
cesRealServerProbeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cesRealServerProbeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerProbeRowStatus.setDescription("The object is used for adding/deleting entries from this table.")
_CesDfpAgent_ObjectIdentity = ObjectIdentity
cesDfpAgent = _CesDfpAgent_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 2)
)
_CesStickyConfig_ObjectIdentity = ObjectIdentity
cesStickyConfig = _CesStickyConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 3)
)
_CesNotifControl_ObjectIdentity = ObjectIdentity
cesNotifControl = _CesNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 4)
)
_CesRealServerNotifEnable_Type = TruthValue
_CesRealServerNotifEnable_Object = MibScalar
cesRealServerNotifEnable = _CesRealServerNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 4, 1),
    _CesRealServerNotifEnable_Type()
)
cesRealServerNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesRealServerNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerNotifEnable.setDescription("This object is used for enabling/disabling notifications related to real servers.")
_CesNotificationObjects_ObjectIdentity = ObjectIdentity
cesNotificationObjects = _CesNotificationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 5)
)


class _CesRealServerName_Type(SnmpAdminString):
    """Custom type cesRealServerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CesRealServerName_Type.__name__ = "SnmpAdminString"
_CesRealServerName_Object = MibScalar
cesRealServerName = _CesRealServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 5, 1),
    _CesRealServerName_Type()
)
cesRealServerName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cesRealServerName.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerName.setDescription("This object identifies the real server name that are sent in notifications. This object contains the value of object cesRserverName. This object is set to zero length octet string value if the real server name is not available or applicable.")


class _CesProbeName_Type(SnmpAdminString):
    """Custom type cesProbeName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CesProbeName_Type.__name__ = "SnmpAdminString"
_CesProbeName_Object = MibScalar
cesProbeName = _CesProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 5, 2),
    _CesProbeName_Type()
)
cesProbeName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cesProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cesProbeName.setDescription("This object identifies the probe name that are sent in notification. This object must correspond to an entry in cslbxProbeCfgTable. This object is set to zero length octet string value if the probe is not available/applicable.")


class _CesServerFarmName_Type(SnmpAdminString):
    """Custom type cesServerFarmName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CesServerFarmName_Type.__name__ = "SnmpAdminString"
_CesServerFarmName_Object = MibScalar
cesServerFarmName = _CesServerFarmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 1, 5, 3),
    _CesServerFarmName_Type()
)
cesServerFarmName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cesServerFarmName.setStatus("current")
if mibBuilder.loadTexts:
    cesServerFarmName.setDescription("This object identifies the server farm name that are sent in notifications. This object contains the value of object slbServerFarmName. This object is set to zero length octet string value if the server farm name is not available or applicable.")
_CiscoEnhancedSlbMIBConformance_ObjectIdentity = ObjectIdentity
ciscoEnhancedSlbMIBConformance = _CiscoEnhancedSlbMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2)
)
_CiscoEnhancedSlbMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEnhancedSlbMIBCompliances = _CiscoEnhancedSlbMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1)
)
_CiscoEnhancedSlbMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEnhancedSlbMIBGroups = _CiscoEnhancedSlbMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2)
)

# Managed Objects groups

cesRealServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 1)
)
cesRealServerGroup.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverDescription"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverMaxConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverMinConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminWeight"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRedirectRelocationStr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRedirectPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRedirectCode"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStatechangeDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRowStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeRowStatus"))
)
if mibBuilder.loadTexts:
    cesRealServerGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cesRealServerGroup.setDescription("This group contains objects applicable for Rserver configuration. cesRealServerGroup object is superseded by cesRealServerGroupRev1.")

cesRealServerFarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 3)
)
cesRealServerFarmGroup.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminWeight"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperWeight"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverMaxConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverMinConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStateDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverTotalConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverFailedConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverDroppedConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverCurrentConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverRowStatus"))
)
if mibBuilder.loadTexts:
    cesRealServerFarmGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cesRealServerFarmGroup.setDescription("The group contains obbjects for real server configuration in a server farm. cesRealServerFarmGroup object is superseded by cesRealServerFarmGroup2.")

cesNotificationObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 9)
)
cesNotificationObjectGroup.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesProbeName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifEnable"))
)
if mibBuilder.loadTexts:
    cesNotificationObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cesNotificationObjectGroup.setDescription("This group contains objects related to notification.")

cesRealServerGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 12)
)
cesRealServerGroupRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverDescription"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverMaxConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverMinConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminWeight"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRedirectRelocationStr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRedirectCode"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRedirectPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStatechangeDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverRowStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverTotalConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverFailedConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverCurrConns"))
)
if mibBuilder.loadTexts:
    cesRealServerGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerGroupRev1.setDescription("This group contains objects applicable for Rserver configuration. cesRealServerGroupRev1 object is superseded by NA.")

cesRserverProbeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 13)
)
cesRserverProbeGroup.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeRowStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbesPassed"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbesFailed"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeHealthMonState"))
)
if mibBuilder.loadTexts:
    cesRserverProbeGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cesRserverProbeGroup.setDescription("This group contains objects applicable for Rserver probe configuration and Rserver probe statistics. cesRserverProbeGroup object is superseded by NA.")

cesRealserverProbeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 14)
)
cesRealserverProbeGroup.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerProbeStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerProbeRowStatus"))
)
if mibBuilder.loadTexts:
    cesRealserverProbeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cesRealserverProbeGroup.setDescription("This group contains objects applicable for real server probe configuration.")

cesRserverProbeGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 15)
)
cesRserverProbeGroupRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeRowStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbesPassed"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbesFailed"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeHealthMonState"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeLastProbeTime"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeLastActiveTime"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeLastFailedTime"))
)
if mibBuilder.loadTexts:
    cesRserverProbeGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cesRserverProbeGroupRev1.setDescription("This group contains objects applicable for Rserver probe configuration and Rserver probe statistics.")

cesRealServerFarmGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 19)
)
cesRealServerFarmGroupRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminWeight"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperWeight"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverMaxConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverMinConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStateDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverTotalConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverFailedConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverDroppedConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverCurrentConns"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStorageType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverRowStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverDescr"))
)
if mibBuilder.loadTexts:
    cesRealServerFarmGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cesRealServerFarmGroupRev1.setDescription("The group contains objects for real server configuration in a server farm. cesRealServerFarmGroupRev1 object is superseded by NA.")

cesRealServerFarmBuddyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 22)
)
cesRealServerFarmBuddyGroup.setObjects(
    ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBuddyGroup")
)
if mibBuilder.loadTexts:
    cesRealServerFarmBuddyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerFarmBuddyGroup.setDescription("The group contains objects for buddy group configuration of real server in a server farm.")

cesRealServerGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 23)
)
cesRealServerGroupRev2.setObjects(
    ("CISCO-ENHANCED-SLB-MIB", "cesRserverLocality")
)
if mibBuilder.loadTexts:
    cesRealServerGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cesRealServerGroupRev2.setDescription("This group contains object indicates the current locality state of the real server.")


# Notification objects

cesRealServerStateUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 1)
)
cesRealServerStateUp.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"))
)
if mibBuilder.loadTexts:
    cesRealServerStateUp.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cesRealServerStateUp.setDescription("This notification is generated when a real server changes to 'inservice' state by the user intervention. The cesServerFarmName refers to the server farm to which the real server identified by the cesRealServerName is associated. The cesServerFarmRserverBackupPort refers to the real server port. This object contains the value of cesServerFarmRserverPort. cesRealServerStateUp object is superseded by cesRealServerStateUpRev1.")

cesRealServerStateDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 2)
)
cesRealServerStateDown.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStateDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"))
)
if mibBuilder.loadTexts:
    cesRealServerStateDown.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cesRealServerStateDown.setDescription("This notification is generated when a real server changes to 'outOfService' state by the user intervention. The cesServerFarmName refers to the server farm to which the real server identified by the cesRealServerName is associated. The cesServerFarmRserverBackupPort refers to the real server port. This object contains the value of cesServerFarmRserverPort. cesRealServerStateDown object is superseded by cesRealServerStateDownRev1.")

cesRealServerStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 3)
)
cesRealServerStateChange.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStateDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesProbeName"))
)
if mibBuilder.loadTexts:
    cesRealServerStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cesRealServerStateChange.setDescription("This notification generated when a real server changes to a new state other than that is initiated by the user. This notification is sent for the reasons that are specified in objects: cesServerFarmRserverOperStatus cesRserverStatechangeDescr. The cesServerFarmName refers to the server farm to which the real server identified by the cesRealServerName is associated. The cesServerFarmRserverBackupPort refers to the real server port. This object contains the value of cesServerFarmRserverPort. The cesProbeName object with zero length octet string specifies that real server state change is not due to probe failure. cesRealServerStateChange object is superseded by cesRealServerStateChangeRev1.")

cesRserverStateUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 4)
)
cesRserverStateUp.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"))
)
if mibBuilder.loadTexts:
    cesRserverStateUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRserverStateUp.setDescription("This notification is generated when the real server identified in cesRserverTable changes state to 'inservice' by the user intervention.")

cesRserverStateDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 5)
)
cesRserverStateDown.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"))
)
if mibBuilder.loadTexts:
    cesRserverStateDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRserverStateDown.setDescription("This notification is generated when the real server identified in cesRserverTable changes to 'outOfService' state by the user intervention.")

cesRserverStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 6)
)
cesRserverStateChange.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStatechangeDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesProbeName"))
)
if mibBuilder.loadTexts:
    cesRserverStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRserverStateChange.setDescription("This notification generated when the real server identified in cesRserverTable changes to a new state other than that is initiated by the user. This notification is sent for the reasons that are specified in objects: cesRserverOperStatus cesRserverStatechangeDescr. The cesProbeName object with zero length octet string specifies that real server state change is not due to probe failure.")

cesRealServerStateUpRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 7)
)
cesRealServerStateUpRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverDescr"))
)
if mibBuilder.loadTexts:
    cesRealServerStateUpRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRealServerStateUpRev1.setDescription("This notification is generated when a real server changes to 'inservice' state by the user intervention. The cesServerFarmName refers to the server farm to which the real server identified by the cesRealServerName is associated. The cesServerFarmRserverBackupPort refers to the real server port. This object contains the value of cesServerFarmRserverPort. The cesServerFarmRserverAdminStatus refers to the administrative state of the real server. The cesServerFarmRserverOperStatus refers to the current state of the real server. The cesRserverIpAddress refers to the internet address of the real server. The cesRserverIpAddressType refers to the type of internet address in cesRserverIpAddress. The cesServerFarmRserverDescr refers to the description configured for the real server.")

cesRealServerStateDownRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 8)
)
cesRealServerStateDownRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStateDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverDescr"))
)
if mibBuilder.loadTexts:
    cesRealServerStateDownRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRealServerStateDownRev1.setDescription("This notification is generated when a real server changes to 'outOfService' state by the user intervention. The cesServerFarmName refers to the server farm to which the real server identified by the cesRealServerName is associated. The cesServerFarmRserverBackupPort refers to the real server port. This object contains the value of cesServerFarmRserverPort. The cesServerFarmRserverAdminStatus refers to the administrative state of the real server. The cesServerFarmRserverOperStatus refers to the current state of the real server. The cesRserverIpAddress refers to the internet address of the real server. The cesRserverIpAddressType refers to the type of internet address in cesRserverIpAddress. The cesServerFarmRserverDescr refers to the description configured for the real server.")

cesRealServerStateChangeRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 9)
)
cesRealServerStateChangeRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverBackupPort"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverAdminStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverOperStatus"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverStateDescr"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddressType"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverIpAddress"),
        ("CISCO-ENHANCED-SLB-MIB", "cesProbeName"),
        ("CISCO-ENHANCED-SLB-MIB", "cesServerFarmRserverDescr"))
)
if mibBuilder.loadTexts:
    cesRealServerStateChangeRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRealServerStateChangeRev1.setDescription("This notification is generated when a real server changes to a new state other than that is initiated by the user. This notification is sent for the reasons that are specified in objects: cesServerFarmRserverOperStatus cesRserverStatechangeDescr. The cesServerFarmName refers to the server farm to which the real server identified by the cesRealServerName is associated. The cesServerFarmRserverBackupPort refers to the real server port. This object contains the value of cesServerFarmRserverPort. The cesServerFarmRserverAdminStatus refers to the administrative state of the real server. The cesRserverIpAddress refers to the internet address of the real server. The cesRserverIpAddressType refers to the type of internet address in cesRserverIpAddress. The cesProbeName object with zero length octet string specifies that real server state change is not due to probe failure. The cesServerFarmRserverDescr refers to the description configured for the real server.")

cesRserverLocalityChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 0, 10)
)
cesRserverLocalityChange.setObjects(
    ("CISCO-ENHANCED-SLB-MIB", "cesRserverLocality")
)
if mibBuilder.loadTexts:
    cesRserverLocalityChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRserverLocalityChange.setDescription("This notification is generated when the system detects the change of cesRserverLocality object value.")


# Notifications groups

cesRealServerNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 10)
)
cesRealServerNotifGroup.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateUp"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateDown"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateChange"))
)
if mibBuilder.loadTexts:
    cesRealServerNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cesRealServerNotifGroup.setDescription("This group contains real server Notifications. cesRealServerNotifGroup object is superseded by cesRealServerNotifGroupRev1.")

cesRealServerNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 11)
)
cesRealServerNotifGroupRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateUp"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateDown"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateChange"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStateUp"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStateDown"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStateChange"))
)
if mibBuilder.loadTexts:
    cesRealServerNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRealServerNotifGroupRev1.setDescription("This group contains real server Notifications. cesRealServerNotifGroupRev1 object is superseded by cesRealServerNotifGroupRev2.")

cesRealServerNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 21)
)
cesRealServerNotifGroupRev2.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateUpRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateDownRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerStateChangeRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStateUp"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStateDown"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverStateChange"))
)
if mibBuilder.loadTexts:
    cesRealServerNotifGroupRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRealServerNotifGroupRev2.setDescription("This group contains real server Notifications. cesRealServerNotifGroupRev2 object is superseded by NA.")

cesRealServerNotifGroupRev3 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 2, 24)
)
cesRealServerNotifGroupRev3.setObjects(
    ("CISCO-ENHANCED-SLB-MIB", "cesRserverLocalityChange")
)
if mibBuilder.loadTexts:
    cesRealServerNotifGroupRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cesRealServerNotifGroupRev3.setDescription("This group contain real server Locality state change Notification.")


# Agent capabilities


# Module compliance

ciscoEnhancedSlbMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 1)
)
ciscoEnhancedSlbMIBCompliance.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB")

ciscoEnhancedSlbMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 2)
)
ciscoEnhancedSlbMIBComplianceRev1.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB")

ciscoEnhancedSlbMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 3)
)
ciscoEnhancedSlbMIBComplianceRev2.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealserverProbeGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB.")

ciscoEnhancedSlbMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 4)
)
ciscoEnhancedSlbMIBComplianceRev3.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealserverProbeGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB.")

ciscoEnhancedSlbMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 5)
)
ciscoEnhancedSlbMIBComplianceRev4.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealserverProbeGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB.")

ciscoEnhancedSlbMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 6)
)
ciscoEnhancedSlbMIBComplianceRev5.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealserverProbeGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmBuddyGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroupRev2"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev5.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB.")

ciscoEnhancedSlbMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 470, 2, 1, 7)
)
ciscoEnhancedSlbMIBComplianceRev6.setObjects(
      *(("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerGroupRev2"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRserverProbeGroupRev1"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealserverProbeGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerFarmBuddyGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesNotificationObjectGroup"),
        ("CISCO-ENHANCED-SLB-MIB", "cesRealServerNotifGroupRev3"))
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbMIBComplianceRev6.setDescription("The compliance statement for entities which implement the Cisco Enhanced SLB MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENHANCED-SLB-MIB",
    **{"CiscoRserverAdminStatus": CiscoRserverAdminStatus,
       "SlbRserverLocalityState": SlbRserverLocalityState,
       "ciscoEnhancedSlbMIB": ciscoEnhancedSlbMIB,
       "ciscoEnhancedSlbMIBNotifs": ciscoEnhancedSlbMIBNotifs,
       "cesRealServerStateUp": cesRealServerStateUp,
       "cesRealServerStateDown": cesRealServerStateDown,
       "cesRealServerStateChange": cesRealServerStateChange,
       "cesRserverStateUp": cesRserverStateUp,
       "cesRserverStateDown": cesRserverStateDown,
       "cesRserverStateChange": cesRserverStateChange,
       "cesRealServerStateUpRev1": cesRealServerStateUpRev1,
       "cesRealServerStateDownRev1": cesRealServerStateDownRev1,
       "cesRealServerStateChangeRev1": cesRealServerStateChangeRev1,
       "cesRserverLocalityChange": cesRserverLocalityChange,
       "ciscoEnhancedSlbMIBObjects": ciscoEnhancedSlbMIBObjects,
       "cesRealServer": cesRealServer,
       "cesRserverTable": cesRserverTable,
       "cesRserverEntry": cesRserverEntry,
       "cesRserverName": cesRserverName,
       "cesRserverType": cesRserverType,
       "cesRserverIpAddressType": cesRserverIpAddressType,
       "cesRserverIpAddress": cesRserverIpAddress,
       "cesRserverDescription": cesRserverDescription,
       "cesRserverMaxConns": cesRserverMaxConns,
       "cesRserverMinConns": cesRserverMinConns,
       "cesRserverAdminWeight": cesRserverAdminWeight,
       "cesRserverRedirectRelocationStr": cesRserverRedirectRelocationStr,
       "cesRserverRedirectCode": cesRserverRedirectCode,
       "cesRserverRedirectPort": cesRserverRedirectPort,
       "cesRserverAdminStatus": cesRserverAdminStatus,
       "cesRserverOperStatus": cesRserverOperStatus,
       "cesRserverStatechangeDescr": cesRserverStatechangeDescr,
       "cesRserverStorageType": cesRserverStorageType,
       "cesRserverRowStatus": cesRserverRowStatus,
       "cesRserverTotalConns": cesRserverTotalConns,
       "cesRserverFailedConns": cesRserverFailedConns,
       "cesRserverCurrConns": cesRserverCurrConns,
       "cesRserverLocality": cesRserverLocality,
       "cesRserverProbeTable": cesRserverProbeTable,
       "cesRserverProbeEntry": cesRserverProbeEntry,
       "cesRserverProbeName": cesRserverProbeName,
       "cesRserverProbeStorageType": cesRserverProbeStorageType,
       "cesRserverProbeRowStatus": cesRserverProbeRowStatus,
       "cesRserverProbesPassed": cesRserverProbesPassed,
       "cesRserverProbesFailed": cesRserverProbesFailed,
       "cesRserverProbeHealthMonState": cesRserverProbeHealthMonState,
       "cesRserverProbeLastProbeTime": cesRserverProbeLastProbeTime,
       "cesRserverProbeLastActiveTime": cesRserverProbeLastActiveTime,
       "cesRserverProbeLastFailedTime": cesRserverProbeLastFailedTime,
       "cesServerFarmRserverTable": cesServerFarmRserverTable,
       "cesServerFarmRserverEntry": cesServerFarmRserverEntry,
       "cesServerFarmRserverPort": cesServerFarmRserverPort,
       "cesServerFarmRserverAdminWeight": cesServerFarmRserverAdminWeight,
       "cesServerFarmRserverOperWeight": cesServerFarmRserverOperWeight,
       "cesServerFarmRserverMaxConns": cesServerFarmRserverMaxConns,
       "cesServerFarmRserverMinConns": cesServerFarmRserverMinConns,
       "cesServerFarmRserverAdminStatus": cesServerFarmRserverAdminStatus,
       "cesServerFarmRserverOperStatus": cesServerFarmRserverOperStatus,
       "cesServerFarmRserverStateDescr": cesServerFarmRserverStateDescr,
       "cesServerFarmRserverBackupName": cesServerFarmRserverBackupName,
       "cesServerFarmRserverBackupPort": cesServerFarmRserverBackupPort,
       "cesServerFarmRserverTotalConns": cesServerFarmRserverTotalConns,
       "cesServerFarmRserverFailedConns": cesServerFarmRserverFailedConns,
       "cesServerFarmRserverDroppedConns": cesServerFarmRserverDroppedConns,
       "cesServerFarmRserverCurrentConns": cesServerFarmRserverCurrentConns,
       "cesServerFarmRserverStorageType": cesServerFarmRserverStorageType,
       "cesServerFarmRserverRowStatus": cesServerFarmRserverRowStatus,
       "cesServerFarmRserverDescr": cesServerFarmRserverDescr,
       "cesServerFarmRserverBuddyGroup": cesServerFarmRserverBuddyGroup,
       "cesRealServerProbeTable": cesRealServerProbeTable,
       "cesRealServerProbeEntry": cesRealServerProbeEntry,
       "cesRealServerProbeStorageType": cesRealServerProbeStorageType,
       "cesRealServerProbeRowStatus": cesRealServerProbeRowStatus,
       "cesDfpAgent": cesDfpAgent,
       "cesStickyConfig": cesStickyConfig,
       "cesNotifControl": cesNotifControl,
       "cesRealServerNotifEnable": cesRealServerNotifEnable,
       "cesNotificationObjects": cesNotificationObjects,
       "cesRealServerName": cesRealServerName,
       "cesProbeName": cesProbeName,
       "cesServerFarmName": cesServerFarmName,
       "ciscoEnhancedSlbMIBConformance": ciscoEnhancedSlbMIBConformance,
       "ciscoEnhancedSlbMIBCompliances": ciscoEnhancedSlbMIBCompliances,
       "ciscoEnhancedSlbMIBCompliance": ciscoEnhancedSlbMIBCompliance,
       "ciscoEnhancedSlbMIBComplianceRev1": ciscoEnhancedSlbMIBComplianceRev1,
       "ciscoEnhancedSlbMIBComplianceRev2": ciscoEnhancedSlbMIBComplianceRev2,
       "ciscoEnhancedSlbMIBComplianceRev3": ciscoEnhancedSlbMIBComplianceRev3,
       "ciscoEnhancedSlbMIBComplianceRev4": ciscoEnhancedSlbMIBComplianceRev4,
       "ciscoEnhancedSlbMIBComplianceRev5": ciscoEnhancedSlbMIBComplianceRev5,
       "ciscoEnhancedSlbMIBComplianceRev6": ciscoEnhancedSlbMIBComplianceRev6,
       "ciscoEnhancedSlbMIBGroups": ciscoEnhancedSlbMIBGroups,
       "cesRealServerGroup": cesRealServerGroup,
       "cesRealServerFarmGroup": cesRealServerFarmGroup,
       "cesNotificationObjectGroup": cesNotificationObjectGroup,
       "cesRealServerNotifGroup": cesRealServerNotifGroup,
       "cesRealServerNotifGroupRev1": cesRealServerNotifGroupRev1,
       "cesRealServerGroupRev1": cesRealServerGroupRev1,
       "cesRserverProbeGroup": cesRserverProbeGroup,
       "cesRealserverProbeGroup": cesRealserverProbeGroup,
       "cesRserverProbeGroupRev1": cesRserverProbeGroupRev1,
       "cesRealServerFarmGroupRev1": cesRealServerFarmGroupRev1,
       "cesRealServerNotifGroupRev2": cesRealServerNotifGroupRev2,
       "cesRealServerFarmBuddyGroup": cesRealServerFarmBuddyGroup,
       "cesRealServerGroupRev2": cesRealServerGroupRev2,
       "cesRealServerNotifGroupRev3": cesRealServerNotifGroupRev3}
)
