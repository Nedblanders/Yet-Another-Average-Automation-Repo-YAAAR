# SNMP MIB module (CISCO-TRANSACTION-CONNECTION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRANSACTION-CONNECTION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:49 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoTransactionConnectionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 144)
)
if mibBuilder.loadTexts:
    ciscoTransactionConnectionMIB.setRevisions(
        ("2005-12-22 00:00",
         "1999-08-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTransactionConnectionMIB.setLastUpdated("200512220000Z")
if mibBuilder.loadTexts:
    ciscoTransactionConnectionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTransactionConnectionMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: ctrc-dev@external.cisco.com")
if mibBuilder.loadTexts:
    ciscoTransactionConnectionMIB.setDescription("The MIB module for retrieving Cisco Transaction Connection configuration and status. Cisco Transaction Connection routes transactions between IBM CICS (Customer Information Control System) hosts and clients using the ISC (Inter-System Communication) protocol.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTransConnMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTransConnMIBObjects = _CiscoTransConnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1)
)
_CtcLicense_ObjectIdentity = ObjectIdentity
ctcLicense = _CtcLicense_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 1)
)
if mibBuilder.loadTexts:
    ctcLicense.setStatus("current")
if mibBuilder.loadTexts:
    ctcLicense.setDescription("An object containing a Cisco Transaction Connection license.")


class _CtcLicenseState_Type(Integer32):
    """Custom type ctcLicenseState based on Integer32"""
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
        *(("unconfigured", 1),
          ("notValidatedYet", 2),
          ("badKey", 3),
          ("licenseOK", 4),
          ("expired", 5))
    )


_CtcLicenseState_Type.__name__ = "Integer32"
_CtcLicenseState_Object = MibScalar
ctcLicenseState = _CtcLicenseState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 1, 1),
    _CtcLicenseState_Type()
)
ctcLicenseState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcLicenseState.setStatus("current")
if mibBuilder.loadTexts:
    ctcLicenseState.setDescription("The state of the Transaction Connection license. unconfigured : A license key has not been provided. notValidatedYet : A license key has been provided, but it cannot be validated until a server is created. When the first server is created, the license key is validated, changing the license state to one of the following. badKey : The content of ctcLicenseKey is not a valid license key. licenseOK : The license has been validated. expired : The expiration date of the license has passed.")


class _CtcLicenseKey_Type(OctetString):
    """Custom type ctcLicenseKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_CtcLicenseKey_Type.__name__ = "OctetString"
_CtcLicenseKey_Object = MibScalar
ctcLicenseKey = _CtcLicenseKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 1, 2),
    _CtcLicenseKey_Type()
)
ctcLicenseKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcLicenseKey.setStatus("current")
if mibBuilder.loadTexts:
    ctcLicenseKey.setDescription("A Transaction Connection license key. The field must be exactly 32 hexadecimal characters in length.")
_CtcLicenseMaxConn_Type = Unsigned32
_CtcLicenseMaxConn_Object = MibScalar
ctcLicenseMaxConn = _CtcLicenseMaxConn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 1, 3),
    _CtcLicenseMaxConn_Type()
)
ctcLicenseMaxConn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcLicenseMaxConn.setStatus("current")
if mibBuilder.loadTexts:
    ctcLicenseMaxConn.setDescription("The maximum number of connections allowed by the license. This field contains zero if the license is for an unlimited number of connections or if the ctcLicenseState is not licenseOK.")
_CtcLicenseCurrConn_Type = Unsigned32
_CtcLicenseCurrConn_Object = MibScalar
ctcLicenseCurrConn = _CtcLicenseCurrConn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 1, 4),
    _CtcLicenseCurrConn_Type()
)
ctcLicenseCurrConn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcLicenseCurrConn.setStatus("current")
if mibBuilder.loadTexts:
    ctcLicenseCurrConn.setDescription("Current number of connections in use. Normally, the value of this field should be less then or equal to the value in ctcLicenseMaxConn if it is not zero. However, when a license key is changed to decrease the maximum number ofconnections, the value of this field may temporarily exceed the limit. When this occurs, existing connections will not be deleted automatically to meet the new, smaller limit. New connections will be denied until the existing connections voluntarily disconnect.")
_CtcLicenseExpiration_Type = DateAndTime
_CtcLicenseExpiration_Object = MibScalar
ctcLicenseExpiration = _CtcLicenseExpiration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 1, 5),
    _CtcLicenseExpiration_Type()
)
ctcLicenseExpiration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcLicenseExpiration.setStatus("current")
if mibBuilder.loadTexts:
    ctcLicenseExpiration.setDescription("The expiration date of the Transaction Connection license. This object contains a valid expiration date only if the license is not permanent.")
_CtcDestinationTable_Object = MibTable
ctcDestinationTable = _CtcDestinationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 2)
)
if mibBuilder.loadTexts:
    ctcDestinationTable.setStatus("current")
if mibBuilder.loadTexts:
    ctcDestinationTable.setDescription("A table containing Cisco Transaction Connection destination configurations.")
_CtcDestinationEntry_Object = MibTableRow
ctcDestinationEntry = _CtcDestinationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 2, 1)
)
ctcDestinationEntry.setIndexNames(
    (0, "CISCO-TRANSACTION-CONNECTION-MIB", "ctcDestinationName"),
)
if mibBuilder.loadTexts:
    ctcDestinationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctcDestinationEntry.setDescription("A row containing a Cisco Transaction Connection destination configuration.")


class _CtcDestinationName_Type(SnmpAdminString):
    """Custom type ctcDestinationName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CtcDestinationName_Type.__name__ = "SnmpAdminString"
_CtcDestinationName_Object = MibTableColumn
ctcDestinationName = _CtcDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 2, 1, 1),
    _CtcDestinationName_Type()
)
ctcDestinationName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    ctcDestinationName.setDescription("The destination name.")


class _CtcDestinationRemoteLUName_Type(SnmpAdminString):
    """Custom type ctcDestinationRemoteLUName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 17),
    )


_CtcDestinationRemoteLUName_Type.__name__ = "SnmpAdminString"
_CtcDestinationRemoteLUName_Object = MibTableColumn
ctcDestinationRemoteLUName = _CtcDestinationRemoteLUName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 2, 1, 2),
    _CtcDestinationRemoteLUName_Type()
)
ctcDestinationRemoteLUName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcDestinationRemoteLUName.setStatus("current")
if mibBuilder.loadTexts:
    ctcDestinationRemoteLUName.setDescription("The Remote LU (Logical Unit) name of the destination target.")


class _CtcDestinationModeName_Type(SnmpAdminString):
    """Custom type ctcDestinationModeName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 10),
    )


_CtcDestinationModeName_Type.__name__ = "SnmpAdminString"
_CtcDestinationModeName_Object = MibTableColumn
ctcDestinationModeName = _CtcDestinationModeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 2, 1, 3),
    _CtcDestinationModeName_Type()
)
ctcDestinationModeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcDestinationModeName.setStatus("current")
if mibBuilder.loadTexts:
    ctcDestinationModeName.setDescription("The mode name of the destination target. In SNA, a mode name is the name used by the initiator of a session to designate the characteristics desired for that session, such as traffic pacing values, message length limits, and the class of service within the transport network.")
_CtcDestinationNumHits_Type = Unsigned32
_CtcDestinationNumHits_Object = MibTableColumn
ctcDestinationNumHits = _CtcDestinationNumHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 2, 1, 4),
    _CtcDestinationNumHits_Type()
)
ctcDestinationNumHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcDestinationNumHits.setStatus("current")
if mibBuilder.loadTexts:
    ctcDestinationNumHits.setDescription("The number of hits the destination target has received. A hit is registered each time a route is looked up. This means that every time a connection is established, one destination target of the route has its hit count incremented.")
_CtcRouteTable_Object = MibTable
ctcRouteTable = _CtcRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 3)
)
if mibBuilder.loadTexts:
    ctcRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    ctcRouteTable.setDescription("A table containing Cisco Transaction Connection route configurations.")
_CtcRouteEntry_Object = MibTableRow
ctcRouteEntry = _CtcRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 3, 1)
)
ctcRouteEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctcRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctcRouteEntry.setDescription("A row containing a Cisco Transaction Connection destination configuration.")
_CtcRouteOwningServer_Type = Unsigned32
_CtcRouteOwningServer_Object = MibTableColumn
ctcRouteOwningServer = _CtcRouteOwningServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 3, 1, 1),
    _CtcRouteOwningServer_Type()
)
ctcRouteOwningServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcRouteOwningServer.setStatus("current")
if mibBuilder.loadTexts:
    ctcRouteOwningServer.setDescription("The ctcServerIndex of the server that owns this route.")


class _CtcRouteTransactionID_Type(SnmpAdminString):
    """Custom type ctcRouteTransactionID based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CtcRouteTransactionID_Type.__name__ = "SnmpAdminString"
_CtcRouteTransactionID_Object = MibTableColumn
ctcRouteTransactionID = _CtcRouteTransactionID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 3, 1, 2),
    _CtcRouteTransactionID_Type()
)
ctcRouteTransactionID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcRouteTransactionID.setStatus("current")
if mibBuilder.loadTexts:
    ctcRouteTransactionID.setDescription("The transaction ID that this route handles.")


class _CtcRouteDestinationName_Type(SnmpAdminString):
    """Custom type ctcRouteDestinationName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CtcRouteDestinationName_Type.__name__ = "SnmpAdminString"
_CtcRouteDestinationName_Object = MibTableColumn
ctcRouteDestinationName = _CtcRouteDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 3, 1, 3),
    _CtcRouteDestinationName_Type()
)
ctcRouteDestinationName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcRouteDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    ctcRouteDestinationName.setDescription("The name of this route's destination.")
_CtcServerTable_Object = MibTable
ctcServerTable = _CtcServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4)
)
if mibBuilder.loadTexts:
    ctcServerTable.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerTable.setDescription("A table containing Transaction Connection servers.")
_CtcServerEntry_Object = MibTableRow
ctcServerEntry = _CtcServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1)
)
ctcServerEntry.setIndexNames(
    (0, "CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerIndex"),
)
if mibBuilder.loadTexts:
    ctcServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerEntry.setDescription("A row containing a Transaction Connection server. This server routes APPC (Advanced Program-to-Program Communcations) data streams between TCP/IP clients and CICS hosts. Each server will have a unique IP address and port.")
_CtcServerIndex_Type = Unsigned32
_CtcServerIndex_Object = MibTableColumn
ctcServerIndex = _CtcServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 1),
    _CtcServerIndex_Type()
)
ctcServerIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerIndex.setDescription("The index of this server in the server list.")


class _CtcServerName_Type(SnmpAdminString):
    """Custom type ctcServerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CtcServerName_Type.__name__ = "SnmpAdminString"
_CtcServerName_Object = MibTableColumn
ctcServerName = _CtcServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 2),
    _CtcServerName_Type()
)
ctcServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerName.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerName.setDescription("The name of the server.")
_CtcServerListening_Type = TruthValue
_CtcServerListening_Object = MibTableColumn
ctcServerListening = _CtcServerListening_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 3),
    _CtcServerListening_Type()
)
ctcServerListening.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerListening.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerListening.setDescription("This object reflects whether or not the server is listening for connections. A return value of 'true' means the server is actively listening.")


class _CtcServerIPAddr_Type(IpAddress):
    """Custom type ctcServerIPAddr based on IpAddress"""
    defaultHexValue = "00000000"


_CtcServerIPAddr_Type.__name__ = "IpAddress"
_CtcServerIPAddr_Object = MibTableColumn
ctcServerIPAddr = _CtcServerIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 4),
    _CtcServerIPAddr_Type()
)
ctcServerIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerIPAddr.setDescription("This object reflects the IP address for which the server is listening for connections. If it is set to 0.0.0.0, then the server is listening on all IP addresses.")


class _CtcServerPort_Type(Unsigned32):
    """Custom type ctcServerPort based on Unsigned32"""
    defaultValue = 1435

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CtcServerPort_Type.__name__ = "Unsigned32"
_CtcServerPort_Object = MibTableColumn
ctcServerPort = _CtcServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 5),
    _CtcServerPort_Type()
)
ctcServerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerPort.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerPort.setDescription("The port on which the server is listening for connections.")


class _CtcServerDestinationName_Type(SnmpAdminString):
    """Custom type ctcServerDestinationName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CtcServerDestinationName_Type.__name__ = "SnmpAdminString"
_CtcServerDestinationName_Object = MibTableColumn
ctcServerDestinationName = _CtcServerDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 6),
    _CtcServerDestinationName_Type()
)
ctcServerDestinationName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerDestinationName.setDescription("This object reflects the name of this server's default destination.")


class _CtcServerClientTimeout_Type(Unsigned32):
    """Custom type ctcServerClientTimeout based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CtcServerClientTimeout_Type.__name__ = "Unsigned32"
_CtcServerClientTimeout_Object = MibTableColumn
ctcServerClientTimeout = _CtcServerClientTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 7),
    _CtcServerClientTimeout_Type()
)
ctcServerClientTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerClientTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerClientTimeout.setUnits("minutes")
if mibBuilder.loadTexts:
    ctcServerClientTimeout.setDescription("This object reflects the period of time that a client end connection can remain idle before being dropped by a server. The maximum time is 24 hours. If set to 0, the server will never drop the connection due to a timeout event.")


class _CtcServerHostTimeout_Type(Unsigned32):
    """Custom type ctcServerHostTimeout based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CtcServerHostTimeout_Type.__name__ = "Unsigned32"
_CtcServerHostTimeout_Object = MibTableColumn
ctcServerHostTimeout = _CtcServerHostTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 8),
    _CtcServerHostTimeout_Type()
)
ctcServerHostTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerHostTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerHostTimeout.setUnits("minutes")
if mibBuilder.loadTexts:
    ctcServerHostTimeout.setDescription("This object reflects the period of time that a host end connection can remain idle before being dropped by a server. The maximum time is 24 hours. If set to 0, the server will never drop the connection due to a timeout event.")


class _CtcServerWindowSize_Type(Unsigned32):
    """Custom type ctcServerWindowSize based on Unsigned32"""
    defaultValue = 4096


_CtcServerWindowSize_Type.__name__ = "Unsigned32"
_CtcServerWindowSize_Object = MibTableColumn
ctcServerWindowSize = _CtcServerWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 9),
    _CtcServerWindowSize_Type()
)
ctcServerWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerWindowSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ctcServerWindowSize.setDescription("TCP window size for each connection of the Transaction Connection server.")
_CtcServerConnectionCount_Type = Unsigned32
_CtcServerConnectionCount_Object = MibTableColumn
ctcServerConnectionCount = _CtcServerConnectionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 10),
    _CtcServerConnectionCount_Type()
)
ctcServerConnectionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerConnectionCount.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerConnectionCount.setDescription("The number of connections on this server at this moment.")


class _CtcServerProgNameUpperCase_Type(TruthValue):
    """Custom type ctcServerProgNameUpperCase based on TruthValue"""
    defaultValue = 1


_CtcServerProgNameUpperCase_Type.__name__ = "TruthValue"
_CtcServerProgNameUpperCase_Object = MibTableColumn
ctcServerProgNameUpperCase = _CtcServerProgNameUpperCase_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 4, 1, 11),
    _CtcServerProgNameUpperCase_Type()
)
ctcServerProgNameUpperCase.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcServerProgNameUpperCase.setStatus("current")
if mibBuilder.loadTexts:
    ctcServerProgNameUpperCase.setDescription("This object reflects whether or not the server will convert CICS program names to upper case. A return value of 'true' means the server will convert such names to upper case.")
_CtcConnectionTable_Object = MibTable
ctcConnectionTable = _CtcConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5)
)
if mibBuilder.loadTexts:
    ctcConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionTable.setDescription("A table containing connection information. Each row reflects a client connection that is active at this moment.")
_CtcConnectionEntry_Object = MibTableRow
ctcConnectionEntry = _CtcConnectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1)
)
ctcConnectionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctcConnectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionEntry.setDescription("A row containing connection information.")


class _CtcConnectionId_Type(OctetString):
    """Custom type ctcConnectionId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CtcConnectionId_Type.__name__ = "OctetString"
_CtcConnectionId_Object = MibTableColumn
ctcConnectionId = _CtcConnectionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 1),
    _CtcConnectionId_Type()
)
ctcConnectionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionId.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionId.setDescription("The ID of the connection object.")
_CtcConnectionServer_Type = Unsigned32
_CtcConnectionServer_Object = MibTableColumn
ctcConnectionServer = _CtcConnectionServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 2),
    _CtcConnectionServer_Type()
)
ctcConnectionServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionServer.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionServer.setDescription("The ctcServerIndex of the server that owns this connection.")


class _CtcConnectionState_Type(Integer32):
    """Custom type ctcConnectionState based on Integer32"""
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
        *(("reset", 1),
          ("closing", 2),
          ("halt", 3),
          ("receiving", 4))
    )


_CtcConnectionState_Type.__name__ = "Integer32"
_CtcConnectionState_Object = MibTableColumn
ctcConnectionState = _CtcConnectionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 3),
    _CtcConnectionState_Type()
)
ctcConnectionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionState.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionState.setDescription("The state of a connection object. reset : the connection is ready to process data closing : the connection is in the process of closing halt : the connection has halted due to an error condition receiving : the connection is receive normal data")
_CtcConnectionSessionCount_Type = Unsigned32
_CtcConnectionSessionCount_Object = MibTableColumn
ctcConnectionSessionCount = _CtcConnectionSessionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 4),
    _CtcConnectionSessionCount_Type()
)
ctcConnectionSessionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionSessionCount.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionSessionCount.setDescription("The number of sessions currently in use for the connection.")
_CtcConnectionClientIPAddr_Type = IpAddress
_CtcConnectionClientIPAddr_Object = MibTableColumn
ctcConnectionClientIPAddr = _CtcConnectionClientIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 5),
    _CtcConnectionClientIPAddr_Type()
)
ctcConnectionClientIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionClientIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionClientIPAddr.setDescription("IP address of client machine using this connection.")


class _CtcConnectionClientPort_Type(Unsigned32):
    """Custom type ctcConnectionClientPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CtcConnectionClientPort_Type.__name__ = "Unsigned32"
_CtcConnectionClientPort_Object = MibTableColumn
ctcConnectionClientPort = _CtcConnectionClientPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 6),
    _CtcConnectionClientPort_Type()
)
ctcConnectionClientPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionClientPort.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionClientPort.setDescription("Port number used on client machine for this connection.")
_CtcConnectionTotalConversations_Type = Unsigned32
_CtcConnectionTotalConversations_Object = MibTableColumn
ctcConnectionTotalConversations = _CtcConnectionTotalConversations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 7),
    _CtcConnectionTotalConversations_Type()
)
ctcConnectionTotalConversations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionTotalConversations.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionTotalConversations.setDescription("The number of conversations that have been processed by the connection.")
_CtcConnectionConnectTime_Type = DateAndTime
_CtcConnectionConnectTime_Object = MibTableColumn
ctcConnectionConnectTime = _CtcConnectionConnectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 8),
    _CtcConnectionConnectTime_Type()
)
ctcConnectionConnectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionConnectTime.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionConnectTime.setDescription("The moment when the connection was established.")
_CtcConnectionIdleTime_Type = TimeInterval
_CtcConnectionIdleTime_Object = MibTableColumn
ctcConnectionIdleTime = _CtcConnectionIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 9),
    _CtcConnectionIdleTime_Type()
)
ctcConnectionIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionIdleTime.setDescription("Amount of time the connection has gone without activity.")
_CtcConnectionTotalBytesRecvd_Type = Unsigned32
_CtcConnectionTotalBytesRecvd_Object = MibTableColumn
ctcConnectionTotalBytesRecvd = _CtcConnectionTotalBytesRecvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 5, 1, 10),
    _CtcConnectionTotalBytesRecvd_Type()
)
ctcConnectionTotalBytesRecvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcConnectionTotalBytesRecvd.setStatus("current")
if mibBuilder.loadTexts:
    ctcConnectionTotalBytesRecvd.setDescription("The total number of bytes received from client.")
_CtcTransactionTable_Object = MibTable
ctcTransactionTable = _CtcTransactionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6)
)
if mibBuilder.loadTexts:
    ctcTransactionTable.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionTable.setDescription("A table containing transaction information. Each row reflects a host transaction that is active at this moment.")
_CtcTransactionEntry_Object = MibTableRow
ctcTransactionEntry = _CtcTransactionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1)
)
ctcTransactionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctcTransactionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionEntry.setDescription("A row containing transaction information.")


class _CtcTransactionSessionId_Type(OctetString):
    """Custom type ctcTransactionSessionId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CtcTransactionSessionId_Type.__name__ = "OctetString"
_CtcTransactionSessionId_Object = MibTableColumn
ctcTransactionSessionId = _CtcTransactionSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1, 1),
    _CtcTransactionSessionId_Type()
)
ctcTransactionSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcTransactionSessionId.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionSessionId.setDescription("The ID of the transaction session object.")
_CtcTransactionServer_Type = Unsigned32
_CtcTransactionServer_Object = MibTableColumn
ctcTransactionServer = _CtcTransactionServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1, 2),
    _CtcTransactionServer_Type()
)
ctcTransactionServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcTransactionServer.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionServer.setDescription("The ctcServerIndex of the server that owns this transaction.")


class _CtcTransactionConnectionId_Type(OctetString):
    """Custom type ctcTransactionConnectionId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CtcTransactionConnectionId_Type.__name__ = "OctetString"
_CtcTransactionConnectionId_Object = MibTableColumn
ctcTransactionConnectionId = _CtcTransactionConnectionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1, 3),
    _CtcTransactionConnectionId_Type()
)
ctcTransactionConnectionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcTransactionConnectionId.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionConnectionId.setDescription("The ID of the transaction session object's connection.")


class _CtcTransactionState_Type(Integer32):
    """Custom type ctcTransactionState based on Integer32"""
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
        *(("reset", 1),
          ("opening", 2),
          ("sending", 3),
          ("receiving", 4),
          ("exception", 5),
          ("exceptionresponse", 6),
          ("closing", 7))
    )


_CtcTransactionState_Type.__name__ = "Integer32"
_CtcTransactionState_Object = MibTableColumn
ctcTransactionState = _CtcTransactionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1, 4),
    _CtcTransactionState_Type()
)
ctcTransactionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcTransactionState.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionState.setDescription("The state of a connection object. reset : the transaction is ready to process data opening : the transaction is opening a connection sending : the transaction is sending data receiving : the transaction is receiving data exception : the transaction has encountered an error exceptionresponse : the transaction is awaiting an error response closing : the transaction is in the process of closing")


class _CtcTransactionTPName_Type(SnmpAdminString):
    """Custom type ctcTransactionTPName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CtcTransactionTPName_Type.__name__ = "SnmpAdminString"
_CtcTransactionTPName_Object = MibTableColumn
ctcTransactionTPName = _CtcTransactionTPName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1, 5),
    _CtcTransactionTPName_Type()
)
ctcTransactionTPName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcTransactionTPName.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionTPName.setDescription("The transaction program name of the transaction. This is sometimes referred to as the TRANID in CICS.")


class _CtcTransactionUserId_Type(SnmpAdminString):
    """Custom type ctcTransactionUserId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CtcTransactionUserId_Type.__name__ = "SnmpAdminString"
_CtcTransactionUserId_Object = MibTableColumn
ctcTransactionUserId = _CtcTransactionUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 1, 6, 1, 6),
    _CtcTransactionUserId_Type()
)
ctcTransactionUserId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctcTransactionUserId.setStatus("current")
if mibBuilder.loadTexts:
    ctcTransactionUserId.setDescription("The user ID that was used to initiate the transaction.")
_CiscoTransConnMIBConformance_ObjectIdentity = ObjectIdentity
ciscoTransConnMIBConformance = _CiscoTransConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3)
)
_CiscoTransConnMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTransConnMIBCompliances = _CiscoTransConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 1)
)
_CiscoTransConnMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTransConnMIBGroups = _CiscoTransConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2)
)

# Managed Objects groups

ciscoTransConnLicenseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2, 1)
)
ciscoTransConnLicenseGroup.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ctcLicenseState"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcLicenseKey"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcLicenseMaxConn"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcLicenseCurrConn"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcLicenseExpiration"))
)
if mibBuilder.loadTexts:
    ciscoTransConnLicenseGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTransConnLicenseGroup.setDescription("A collection of objects providing Transaction Connection license monitoring.")

ciscoTransConnDestinationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2, 2)
)
ciscoTransConnDestinationGroup.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ctcDestinationName"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcDestinationRemoteLUName"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcDestinationModeName"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcDestinationNumHits"))
)
if mibBuilder.loadTexts:
    ciscoTransConnDestinationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTransConnDestinationGroup.setDescription("A collection of objects providing Transaction Connection destination monitoring.")

ciscoTransConnRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2, 3)
)
ciscoTransConnRouteGroup.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ctcRouteOwningServer"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcRouteTransactionID"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcRouteDestinationName"))
)
if mibBuilder.loadTexts:
    ciscoTransConnRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTransConnRouteGroup.setDescription("A collection of objects providing Transaction Connection route monitoring.")

ciscoTransConnServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2, 4)
)
ciscoTransConnServerGroup.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerIndex"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerName"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerListening"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerIPAddr"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerPort"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerDestinationName"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerClientTimeout"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerHostTimeout"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerWindowSize"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerConnectionCount"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcServerProgNameUpperCase"))
)
if mibBuilder.loadTexts:
    ciscoTransConnServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTransConnServerGroup.setDescription("A collection of objects providing Transaction Connection server monitoring.")

ciscoTransConnConnectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2, 5)
)
ciscoTransConnConnectionGroup.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionId"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionServer"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionState"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionSessionCount"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionClientIPAddr"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionClientPort"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionTotalConversations"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionConnectTime"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionIdleTime"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcConnectionTotalBytesRecvd"))
)
if mibBuilder.loadTexts:
    ciscoTransConnConnectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTransConnConnectionGroup.setDescription("A collection of objects providing Transaction Connection monitoring.")

ciscoTransConnTransactionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 2, 6)
)
ciscoTransConnTransactionGroup.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ctcTransactionSessionId"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcTransactionServer"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcTransactionConnectionId"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcTransactionState"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcTransactionTPName"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ctcTransactionUserId"))
)
if mibBuilder.loadTexts:
    ciscoTransConnTransactionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTransConnTransactionGroup.setDescription("A collection of objects providing Transaction Connection transaction monitoring.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoTransConnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 144, 3, 1, 1)
)
ciscoTransConnMIBCompliance.setObjects(
      *(("CISCO-TRANSACTION-CONNECTION-MIB", "ciscoTransConnLicenseGroup"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ciscoTransConnDestinationGroup"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ciscoTransConnRouteGroup"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ciscoTransConnServerGroup"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ciscoTransConnConnectionGroup"),
        ("CISCO-TRANSACTION-CONNECTION-MIB", "ciscoTransConnTransactionGroup"))
)
if mibBuilder.loadTexts:
    ciscoTransConnMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTransConnMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Transaction Connection MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRANSACTION-CONNECTION-MIB",
    **{"ciscoTransactionConnectionMIB": ciscoTransactionConnectionMIB,
       "ciscoTransConnMIBObjects": ciscoTransConnMIBObjects,
       "ctcLicense": ctcLicense,
       "ctcLicenseState": ctcLicenseState,
       "ctcLicenseKey": ctcLicenseKey,
       "ctcLicenseMaxConn": ctcLicenseMaxConn,
       "ctcLicenseCurrConn": ctcLicenseCurrConn,
       "ctcLicenseExpiration": ctcLicenseExpiration,
       "ctcDestinationTable": ctcDestinationTable,
       "ctcDestinationEntry": ctcDestinationEntry,
       "ctcDestinationName": ctcDestinationName,
       "ctcDestinationRemoteLUName": ctcDestinationRemoteLUName,
       "ctcDestinationModeName": ctcDestinationModeName,
       "ctcDestinationNumHits": ctcDestinationNumHits,
       "ctcRouteTable": ctcRouteTable,
       "ctcRouteEntry": ctcRouteEntry,
       "ctcRouteOwningServer": ctcRouteOwningServer,
       "ctcRouteTransactionID": ctcRouteTransactionID,
       "ctcRouteDestinationName": ctcRouteDestinationName,
       "ctcServerTable": ctcServerTable,
       "ctcServerEntry": ctcServerEntry,
       "ctcServerIndex": ctcServerIndex,
       "ctcServerName": ctcServerName,
       "ctcServerListening": ctcServerListening,
       "ctcServerIPAddr": ctcServerIPAddr,
       "ctcServerPort": ctcServerPort,
       "ctcServerDestinationName": ctcServerDestinationName,
       "ctcServerClientTimeout": ctcServerClientTimeout,
       "ctcServerHostTimeout": ctcServerHostTimeout,
       "ctcServerWindowSize": ctcServerWindowSize,
       "ctcServerConnectionCount": ctcServerConnectionCount,
       "ctcServerProgNameUpperCase": ctcServerProgNameUpperCase,
       "ctcConnectionTable": ctcConnectionTable,
       "ctcConnectionEntry": ctcConnectionEntry,
       "ctcConnectionId": ctcConnectionId,
       "ctcConnectionServer": ctcConnectionServer,
       "ctcConnectionState": ctcConnectionState,
       "ctcConnectionSessionCount": ctcConnectionSessionCount,
       "ctcConnectionClientIPAddr": ctcConnectionClientIPAddr,
       "ctcConnectionClientPort": ctcConnectionClientPort,
       "ctcConnectionTotalConversations": ctcConnectionTotalConversations,
       "ctcConnectionConnectTime": ctcConnectionConnectTime,
       "ctcConnectionIdleTime": ctcConnectionIdleTime,
       "ctcConnectionTotalBytesRecvd": ctcConnectionTotalBytesRecvd,
       "ctcTransactionTable": ctcTransactionTable,
       "ctcTransactionEntry": ctcTransactionEntry,
       "ctcTransactionSessionId": ctcTransactionSessionId,
       "ctcTransactionServer": ctcTransactionServer,
       "ctcTransactionConnectionId": ctcTransactionConnectionId,
       "ctcTransactionState": ctcTransactionState,
       "ctcTransactionTPName": ctcTransactionTPName,
       "ctcTransactionUserId": ctcTransactionUserId,
       "ciscoTransConnMIBConformance": ciscoTransConnMIBConformance,
       "ciscoTransConnMIBCompliances": ciscoTransConnMIBCompliances,
       "ciscoTransConnMIBCompliance": ciscoTransConnMIBCompliance,
       "ciscoTransConnMIBGroups": ciscoTransConnMIBGroups,
       "ciscoTransConnLicenseGroup": ciscoTransConnLicenseGroup,
       "ciscoTransConnDestinationGroup": ciscoTransConnDestinationGroup,
       "ciscoTransConnRouteGroup": ciscoTransConnRouteGroup,
       "ciscoTransConnServerGroup": ciscoTransConnServerGroup,
       "ciscoTransConnConnectionGroup": ciscoTransConnConnectionGroup,
       "ciscoTransConnTransactionGroup": ciscoTransConnTransactionGroup}
)
