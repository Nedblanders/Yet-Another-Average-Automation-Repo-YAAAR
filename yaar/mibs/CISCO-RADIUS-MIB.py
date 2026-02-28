# SNMP MIB module (CISCO-RADIUS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RADIUS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:45 2026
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

(CiscoPort,
 TimeIntervalMin,
 TimeIntervalSec) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort",
    "TimeIntervalMin",
    "TimeIntervalSec")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoRadiusMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288)
)
if mibBuilder.loadTexts:
    ciscoRadiusMIB.setRevisions(
        ("2009-02-06 00:00",
         "2007-07-22 00:00",
         "2007-01-03 00:00",
         "2004-03-03 00:00",
         "2002-11-09 00:00",
         "2002-10-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRadiusMIB.setLastUpdated("200902060000Z")
if mibBuilder.loadTexts:
    ciscoRadiusMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoRadiusMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoRadiusMIB.setDescription("MIB module for monitoring and configuring authentication and logging services using RADIUS (Remote Authentication Dial In User Service) related objects. The RADIUS (RFC2865) framework consists of clients and servers. A client is responsible for passing user information to designated RADIUS servers, and then acting on the response which is returned. RADIUS server is responsible for receiving user connection requests, authenticating the user, and then returning all configuration information necessary for the client to deliver service to the user. This MIB module also contains objects for enabling/disabling telnet and SSH (Secure Shell) authentication. Secure Shell is program which is used to log into another machine over a secured session.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoRadiusAuthKey(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 65),
    )

    if mibBuilder.loadTexts:
        description = "The authentication key of a radius server. The first octet of this object contains the the type of key. The octets following the first octet contain the key. If the value of the first object is ascii value 'p', then the key is in plain text. If the value of first object is ascii value 'e', the key is encrypted. Note that this object has same format as TC DisplayString."


class CiscoRadiusRoundTripTimePercent(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d-2"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents a round-trip time per session expressed as a percent of the round-trip time configured for the RADIUS server."


class CiscoRadiusRetransPercent(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d-2"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the number of retransmisions per session expressed as a percent of the retransmissions configured for the RADIUS server."


# MIB Managed Objects in the order of their OIDs

_CiscoRadiusMIBObjects_ObjectIdentity = ObjectIdentity
ciscoRadiusMIBObjects = _CiscoRadiusMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1)
)
_CrRadiusGenericConfig_ObjectIdentity = ObjectIdentity
crRadiusGenericConfig = _CrRadiusGenericConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1)
)


class _CrRadiusLoginAuthentication_Type(Bits):
    """Custom type crRadiusLoginAuthentication based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("telnet", 0),
          ("console", 1),
          ("http", 2))
    )

_CrRadiusLoginAuthentication_Type.__name__ = "Bits"
_CrRadiusLoginAuthentication_Object = MibScalar
crRadiusLoginAuthentication = _CrRadiusLoginAuthentication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 1),
    _CrRadiusLoginAuthentication_Type()
)
crRadiusLoginAuthentication.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusLoginAuthentication.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusLoginAuthentication.setDescription("The login authentication using RADIUS feature is enabled for telnet/SSH sessions if the 'telnet (0) ' bit is set, and disabled if this bit is reset. The login authentication using RADIUS feature is enabled for console sessions if the 'console (1) ' bit is set, and disabled if this bit is reset. The login authentication using RADIUS feature is enabled for remote web sessions if the 'http (2) ' bit is set, and disabled if this bit is reset.")


class _CrRadiusDeadtime_Type(TimeIntervalMin):
    """Custom type crRadiusDeadtime based on TimeIntervalMin"""
    defaultValue = 0

    subtypeSpec = TimeIntervalMin.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1440),
    )


_CrRadiusDeadtime_Type.__name__ = "TimeIntervalMin"
_CrRadiusDeadtime_Object = MibScalar
crRadiusDeadtime = _CrRadiusDeadtime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 2),
    _CrRadiusDeadtime_Type()
)
crRadiusDeadtime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusDeadtime.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusDeadtime.setUnits("minutes")
if mibBuilder.loadTexts:
    crRadiusDeadtime.setDescription("Indicates the length of time in minutes that the system will mark the server dead when a RADIUS server does not respond to an authentication request. During the interval of the dead time, any authentication request that comes up would not be sent to that RADIUS server that was marked as dead. The default value of 0 means that the RADIUS servers will not be marked dead if they do not respond.")
_CrRadiusAuthKey_Type = CiscoRadiusAuthKey
_CrRadiusAuthKey_Object = MibScalar
crRadiusAuthKey = _CrRadiusAuthKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 3),
    _CrRadiusAuthKey_Type()
)
crRadiusAuthKey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusAuthKey.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusAuthKey.setDescription("The key used in encrypting the packets passed between the RADIUS server and the client. This key must match the one configured on the server. A zero-length string is always returned when this object is read.")


class _CrRadiusTimeout_Type(TimeIntervalSec):
    """Custom type crRadiusTimeout based on TimeIntervalSec"""
    defaultValue = 1

    subtypeSpec = TimeIntervalSec.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CrRadiusTimeout_Type.__name__ = "TimeIntervalSec"
_CrRadiusTimeout_Object = MibScalar
crRadiusTimeout = _CrRadiusTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 4),
    _CrRadiusTimeout_Type()
)
crRadiusTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusTimeout.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    crRadiusTimeout.setDescription("This is the time in seconds between retransmissions to the RADIUS server.")


class _CrRadiusRetransmits_Type(Unsigned32):
    """Custom type crRadiusRetransmits based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CrRadiusRetransmits_Type.__name__ = "Unsigned32"
_CrRadiusRetransmits_Object = MibScalar
crRadiusRetransmits = _CrRadiusRetransmits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 5),
    _CrRadiusRetransmits_Type()
)
crRadiusRetransmits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusRetransmits.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusRetransmits.setUnits("retransmits")
if mibBuilder.loadTexts:
    crRadiusRetransmits.setDescription("The additional number of times the RADIUS server should be tried by the RADIUS client before giving up on the server.")


class _CrRadiusAccountingLogMaxSize_Type(Unsigned32):
    """Custom type crRadiusAccountingLogMaxSize based on Unsigned32"""
    defaultValue = 30000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30000),
    )


_CrRadiusAccountingLogMaxSize_Type.__name__ = "Unsigned32"
_CrRadiusAccountingLogMaxSize_Object = MibScalar
crRadiusAccountingLogMaxSize = _CrRadiusAccountingLogMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 6),
    _CrRadiusAccountingLogMaxSize_Type()
)
crRadiusAccountingLogMaxSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusAccountingLogMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusAccountingLogMaxSize.setUnits("bytes")
if mibBuilder.loadTexts:
    crRadiusAccountingLogMaxSize.setDescription("The maximum size of the accounting log file in bytes. The log file is stored on local persistent storage at the device. If the size is set to a smaller value than the existing one, then smaller log will be available for view by the user.")


class _CrRadiusAccountingMethod_Type(Bits):
    """Custom type crRadiusAccountingMethod based on Bits"""
    namedValues = NamedValues(
        *(("radius", 0),
          ("local", 1))
    )

_CrRadiusAccountingMethod_Type.__name__ = "Bits"
_CrRadiusAccountingMethod_Object = MibScalar
crRadiusAccountingMethod = _CrRadiusAccountingMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 1, 7),
    _CrRadiusAccountingMethod_Type()
)
crRadiusAccountingMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusAccountingMethod.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusAccountingMethod.setDescription("The accounting method on the device. If bit 0 is set, the accounting method is RADIUS. If bit 1 is set, then the accounting method is local. It is possible for the user to set both the bits so that both the RADIUS as well as local accounting methods are used. It is also possible to set none of the methods; in this case the switch will not do any accounting.")
_CrRadiusServerConfig_ObjectIdentity = ObjectIdentity
crRadiusServerConfig = _CrRadiusServerConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2)
)


class _CrRadiusServerTableMaxEntries_Type(Unsigned32):
    """Custom type crRadiusServerTableMaxEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CrRadiusServerTableMaxEntries_Type.__name__ = "Unsigned32"
_CrRadiusServerTableMaxEntries_Object = MibScalar
crRadiusServerTableMaxEntries = _CrRadiusServerTableMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 1),
    _CrRadiusServerTableMaxEntries_Type()
)
crRadiusServerTableMaxEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crRadiusServerTableMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerTableMaxEntries.setDescription("The maximum number of entries that the agent supports in the crRadiusServerTable.")
_CrRadiusServerTable_Object = MibTable
crRadiusServerTable = _CrRadiusServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2)
)
if mibBuilder.loadTexts:
    crRadiusServerTable.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerTable.setDescription("This table lists RADIUS servers.")
_CrRadiusServerEntry_Object = MibTableRow
crRadiusServerEntry = _CrRadiusServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1)
)
crRadiusServerEntry.setIndexNames(
    (0, "CISCO-RADIUS-MIB", "crRadiusServerIndex"),
)
if mibBuilder.loadTexts:
    crRadiusServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerEntry.setDescription("A RADIUS server table entry. Users can add/delete entries in this table using object 'crRadiusServerRowStatus'. An entry cannot be created until following objects are instantiated : - crRadiusServerAddrType - crRadiusServerAddr Also, following objects cannot be modified when 'crRadiusServerRowStatus' is 'active' : - crRadiusServerAddrType - crRadiusServerAddr To modify above objects, the entry must be deleted and re-created with new values of above objects. If 'crRadiusServerKey' is not instantiated or is a zero-length string, then value of the object 'crRadiusAuthkey' is used as the key to communicate with the corresponding RADIUS server.")


class _CrRadiusServerIndex_Type(Unsigned32):
    """Custom type crRadiusServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CrRadiusServerIndex_Type.__name__ = "Unsigned32"
_CrRadiusServerIndex_Object = MibTableColumn
crRadiusServerIndex = _CrRadiusServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 1),
    _CrRadiusServerIndex_Type()
)
crRadiusServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crRadiusServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerIndex.setDescription("An arbitrary integer value, greater than zero, and less than and equal to crRadiusServerTableMaxEntries, which identifies a RADIUS Server in this table. The value of this object must be persistent across reboots/reinitialization of the device.")


class _CrRadiusServerAddrType_Type(InetAddressType):
    """Custom type crRadiusServerAddrType based on InetAddressType"""
    defaultValue = 1


_CrRadiusServerAddrType_Type.__name__ = "InetAddressType"
_CrRadiusServerAddrType_Object = MibTableColumn
crRadiusServerAddrType = _CrRadiusServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 2),
    _CrRadiusServerAddrType_Type()
)
crRadiusServerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerAddrType.setDescription("The type of address of the RADIUS Server as specified by object 'crRadiusServerAddr'.")
_CrRadiusServerAddr_Type = InetAddress
_CrRadiusServerAddr_Object = MibTableColumn
crRadiusServerAddr = _CrRadiusServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 3),
    _CrRadiusServerAddr_Type()
)
crRadiusServerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerAddr.setDescription("The address of the RADIUS Server.")


class _CrRadiusServerAuthPort_Type(CiscoPort):
    """Custom type crRadiusServerAuthPort based on CiscoPort"""
    defaultValue = 1812


_CrRadiusServerAuthPort_Type.__name__ = "CiscoPort"
_CrRadiusServerAuthPort_Object = MibTableColumn
crRadiusServerAuthPort = _CrRadiusServerAuthPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 4),
    _CrRadiusServerAuthPort_Type()
)
crRadiusServerAuthPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerAuthPort.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerAuthPort.setDescription("This is the destination UDP port number to which RADIUS authentication messages should be sent. The RADIUS server will not be used for authentication if this port number is 0.")


class _CrRadiusServerAcctPort_Type(CiscoPort):
    """Custom type crRadiusServerAcctPort based on CiscoPort"""
    defaultValue = 1813


_CrRadiusServerAcctPort_Type.__name__ = "CiscoPort"
_CrRadiusServerAcctPort_Object = MibTableColumn
crRadiusServerAcctPort = _CrRadiusServerAcctPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 5),
    _CrRadiusServerAcctPort_Type()
)
crRadiusServerAcctPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerAcctPort.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerAcctPort.setDescription("This is the destination UDP port number to which RADIUS accounting messages should be sent.")


class _CrRadiusServerKey_Type(CiscoRadiusAuthKey):
    """Custom type crRadiusServerKey based on CiscoRadiusAuthKey"""
    defaultHexValue = "00000000"


_CrRadiusServerKey_Type.__name__ = "CiscoRadiusAuthKey"
_CrRadiusServerKey_Object = MibTableColumn
crRadiusServerKey = _CrRadiusServerKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 6),
    _CrRadiusServerKey_Type()
)
crRadiusServerKey.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerKey.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerKey.setDescription("The key used in encrypting the packets passed between the RADIUS server and the client. This key must match the one configured on the server. A zero-length string is always returned when this object is read. Note that if this object is a zero length string, then 'crRadiusAuthKey' is used as the key for this server.")


class _CrRadiusServerType_Type(Integer32):
    """Custom type crRadiusServerType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("primary", 2))
    )


_CrRadiusServerType_Type.__name__ = "Integer32"
_CrRadiusServerType_Object = MibTableColumn
crRadiusServerType = _CrRadiusServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 7),
    _CrRadiusServerType_Type()
)
crRadiusServerType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerType.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerType.setDescription("Type of the RADIUS server. other (1), - a lower priority server primary (2) - the primary server which is tried first by the RADIUS client.")


class _CrRadiusServerMode_Type(Integer32):
    """Custom type crRadiusServerMode based on Integer32"""
    defaultValue = 2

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
        *(("none", 1),
          ("authAndAcct", 2),
          ("authOnly", 3),
          ("acctOnly", 4))
    )


_CrRadiusServerMode_Type.__name__ = "Integer32"
_CrRadiusServerMode_Object = MibTableColumn
crRadiusServerMode = _CrRadiusServerMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 8),
    _CrRadiusServerMode_Type()
)
crRadiusServerMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerMode.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerMode.setDescription("Mode of the RADIUS server. none (1) - neither authentication nor accounting authAndAcct (2) - both authentication and accounting authOnly (3) - only for authentication acctOnly (4) - only for accounting.")
_CrRadiusServerRowStatus_Type = RowStatus
_CrRadiusServerRowStatus_Object = MibTableColumn
crRadiusServerRowStatus = _CrRadiusServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 9),
    _CrRadiusServerRowStatus_Type()
)
crRadiusServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRowStatus.setDescription("Status of this row.")
_CrRadiusServerRTTThldNorm_Type = CiscoRadiusRoundTripTimePercent
_CrRadiusServerRTTThldNorm_Object = MibTableColumn
crRadiusServerRTTThldNorm = _CrRadiusServerRTTThldNorm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 10),
    _CrRadiusServerRTTThldNorm_Type()
)
crRadiusServerRTTThldNorm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerRTTThldNorm.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRTTThldNorm.setUnits("percent")
if mibBuilder.loadTexts:
    crRadiusServerRTTThldNorm.setDescription("This object represents the normal threshold on the round-trip time of RADIUS authentication messages. This is measured as a percentage of configured round-trip time as per RFC-2865. If the round-trip time is less than or equal to this threshold, the agent generates the crRadiusServerRTTNormNotif notification. The value configured through this object should never be greater than that configured through crRadiusServerRTTThldHi.")
_CrRadiusServerRTTThldHi_Type = CiscoRadiusRoundTripTimePercent
_CrRadiusServerRTTThldHi_Object = MibTableColumn
crRadiusServerRTTThldHi = _CrRadiusServerRTTThldHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 11),
    _CrRadiusServerRTTThldHi_Type()
)
crRadiusServerRTTThldHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerRTTThldHi.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRTTThldHi.setUnits("percent")
if mibBuilder.loadTexts:
    crRadiusServerRTTThldHi.setDescription("This object represents the high threshold on the round-trip time of RADIUS authentication messages. This is measured as a percentage of configured round-trip time as per RFC-2865. If the round-trip time is greater than or equal to this threshold, the agent generates the crRadiusServerRTTHiNotif notification. The value configured through this object should never be smaller than that configured through crRadiusServerRTTThldNorm.")
_CrRadiusServerRetransThldNorm_Type = CiscoRadiusRetransPercent
_CrRadiusServerRetransThldNorm_Object = MibTableColumn
crRadiusServerRetransThldNorm = _CrRadiusServerRetransThldNorm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 12),
    _CrRadiusServerRetransThldNorm_Type()
)
crRadiusServerRetransThldNorm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerRetransThldNorm.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRetransThldNorm.setUnits("percent")
if mibBuilder.loadTexts:
    crRadiusServerRetransThldNorm.setDescription("This object represents the normal threshold on the retransmitted RADIUS authentication messages per session. This is measured as a percentage of crRadiusRetransmits. If the number of retransmits is less than or equal to this threshold, the agent generates the crRadiusServerRetransNormNotif notification. The value configured through this object should never be greater than that configured through crRadiusServerRetransThldHi.")
_CrRadiusServerRetransThldHi_Type = CiscoRadiusRetransPercent
_CrRadiusServerRetransThldHi_Object = MibTableColumn
crRadiusServerRetransThldHi = _CrRadiusServerRetransThldHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 2, 2, 1, 13),
    _CrRadiusServerRetransThldHi_Type()
)
crRadiusServerRetransThldHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crRadiusServerRetransThldHi.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRetransThldHi.setUnits("percent")
if mibBuilder.loadTexts:
    crRadiusServerRetransThldHi.setDescription("This object represents the high threshold on the retransmitted RADIUS authentication messages per session. This is measured as a percentage of crRadiusRetransmits. If the number of retransmits is greater than or equal to this threshold, the agent generates the crRadiusServerRetransHiNotif notification. The value configured through this object should never be smaller than that configured through crRadiusServerRetransThldNorm.")
_CrRadiusAttributesConfig_ObjectIdentity = ObjectIdentity
crRadiusAttributesConfig = _CrRadiusAttributesConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 3)
)
_CrRadiusFramedIpAddrIncluded_Type = TruthValue
_CrRadiusFramedIpAddrIncluded_Object = MibScalar
crRadiusFramedIpAddrIncluded = _CrRadiusFramedIpAddrIncluded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 3, 1),
    _CrRadiusFramedIpAddrIncluded_Type()
)
crRadiusFramedIpAddrIncluded.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusFramedIpAddrIncluded.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusFramedIpAddrIncluded.setDescription("Specifies if Access-Request packets will include Framed-IP-Address attributes.")
_CrRadiusFramedMtu_Type = Unsigned32
_CrRadiusFramedMtu_Object = MibScalar
crRadiusFramedMtu = _CrRadiusFramedMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 3, 2),
    _CrRadiusFramedMtu_Type()
)
crRadiusFramedMtu.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusFramedMtu.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusFramedMtu.setReference("RFC2865: Section 5.12")
if mibBuilder.loadTexts:
    crRadiusFramedMtu.setDescription("Specifies the Framed-MTU attribute value to be sent to the RADIUS server.")
_CrRadiusVlanConfigGroup_ObjectIdentity = ObjectIdentity
crRadiusVlanConfigGroup = _CrRadiusVlanConfigGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4)
)
_CrRadiusVlanAssignmentEnabled_Type = TruthValue
_CrRadiusVlanAssignmentEnabled_Object = MibScalar
crRadiusVlanAssignmentEnabled = _CrRadiusVlanAssignmentEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 1),
    _CrRadiusVlanAssignmentEnabled_Type()
)
crRadiusVlanAssignmentEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusVlanAssignmentEnabled.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusVlanAssignmentEnabled.setDescription("Specifies if VLANs will be assigned by RADIUS server via the tunnel attribute during the authentication.")
_CrVlanGroupTable_Object = MibTable
crVlanGroupTable = _CrVlanGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 2)
)
if mibBuilder.loadTexts:
    crVlanGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    crVlanGroupTable.setDescription("A table containing VLAN Group Mapping information for the purpose of distributing users across multiple VLANs which have the same group name.")
_CrVlanGroupEntry_Object = MibTableRow
crVlanGroupEntry = _CrVlanGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 2, 1)
)
crVlanGroupEntry.setIndexNames(
    (0, "CISCO-RADIUS-MIB", "crVlanGroupName"),
)
if mibBuilder.loadTexts:
    crVlanGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    crVlanGroupEntry.setDescription("An entry containing an VLAN Group Mapping information applicable to a particular VLAN. Entries in this table can be created or deleted using cpaeVlanGroupRowStatus object.")
_CrVlanGroupName_Type = SnmpAdminString
_CrVlanGroupName_Object = MibTableColumn
crVlanGroupName = _CrVlanGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 2, 1, 1),
    _CrVlanGroupName_Type()
)
crVlanGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crVlanGroupName.setStatus("current")
if mibBuilder.loadTexts:
    crVlanGroupName.setDescription("Specifies the name of the VLAN group.")


class _CrVlanGroupVlansLow_Type(OctetString):
    """Custom type crVlanGroupVlansLow based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CrVlanGroupVlansLow_Type.__name__ = "OctetString"
_CrVlanGroupVlansLow_Object = MibTableColumn
crVlanGroupVlansLow = _CrVlanGroupVlansLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 2, 1, 2),
    _CrVlanGroupVlansLow_Type()
)
crVlanGroupVlansLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crVlanGroupVlansLow.setStatus("current")
if mibBuilder.loadTexts:
    crVlanGroupVlansLow.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 0 to 2047. Each octet within this value specifies a set of eight VLANs, with the first octet specifying VLANs 0 through 7, the second octet specifying VLANs 8 through 15, etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN. Thus, each VLAN of the device is represented by a single bit within the value of this object. If that bit has a value of '1' then that VLAN is included in the group; the VLAN is not mapped to the group if its bit has a value of '0'.")


class _CrVlanGroupVlansHigh_Type(OctetString):
    """Custom type crVlanGroupVlansHigh based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CrVlanGroupVlansHigh_Type.__name__ = "OctetString"
_CrVlanGroupVlansHigh_Object = MibTableColumn
crVlanGroupVlansHigh = _CrVlanGroupVlansHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 2, 1, 3),
    _CrVlanGroupVlansHigh_Type()
)
crVlanGroupVlansHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crVlanGroupVlansHigh.setStatus("current")
if mibBuilder.loadTexts:
    crVlanGroupVlansHigh.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 2048 to 4095. Each octet within this value specifies a set of eight VLANs, with the first octet specifying VLANs 2048 through 2055, the second octet specifying VLANs 2056 through 2063, etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN. Thus, each VLAN of the device is represented by a single bit within the value of this object. If that bit has a value of '1' then that VLAN is included in the group; the VLAN is not mapped to the group if its bit has a value of '0'.")
_CrVlanGroupRowStatus_Type = RowStatus
_CrVlanGroupRowStatus_Object = MibTableColumn
crVlanGroupRowStatus = _CrVlanGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 4, 2, 1, 4),
    _CrVlanGroupRowStatus_Type()
)
crVlanGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    crVlanGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    crVlanGroupRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table. The only way to create an entry is by setting the value createAndGo(4), and the only way to delete an entry is by setting the value destroy(6) to this object.")
_CrRadiusKeepAliveConfig_ObjectIdentity = ObjectIdentity
crRadiusKeepAliveConfig = _CrRadiusKeepAliveConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5)
)
_CrRadiusKeepAliveEnabled_Type = TruthValue
_CrRadiusKeepAliveEnabled_Object = MibScalar
crRadiusKeepAliveEnabled = _CrRadiusKeepAliveEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 1),
    _CrRadiusKeepAliveEnabled_Type()
)
crRadiusKeepAliveEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusKeepAliveEnabled.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusKeepAliveEnabled.setDescription("Specifies whether RADIUS keep-alive feature is enabled or not.")
_CrRadiusKeepAliveInterval_Type = Unsigned32
_CrRadiusKeepAliveInterval_Object = MibScalar
crRadiusKeepAliveInterval = _CrRadiusKeepAliveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 2),
    _CrRadiusKeepAliveInterval_Type()
)
crRadiusKeepAliveInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusKeepAliveInterval.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusKeepAliveInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    crRadiusKeepAliveInterval.setDescription("Specifies the RADIUS keep-alive interval value. When the object value of crRadiusKeepAliveEnabled is 'true', a tracking message is sent to every configured RADIUS server at the interval of crRadiusKeepAliveInterval to query the status of the server.")
_CrRadiusKeepAliveServerTable_Object = MibTable
crRadiusKeepAliveServerTable = _CrRadiusKeepAliveServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 3)
)
if mibBuilder.loadTexts:
    crRadiusKeepAliveServerTable.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusKeepAliveServerTable.setDescription("This table contains the keep-alive information on every RADIUS server configured on the system.")
_CrRadiusKeepAliveServerEntry_Object = MibTableRow
crRadiusKeepAliveServerEntry = _CrRadiusKeepAliveServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 3, 1)
)
crRadiusKeepAliveServerEntry.setIndexNames(
    (0, "CISCO-RADIUS-MIB", "crRadiusServerIndex"),
)
if mibBuilder.loadTexts:
    crRadiusKeepAliveServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusKeepAliveServerEntry.setDescription("An entry containing keep-alive information of a corresponding RADIUS server configured in crRadiusServerTable.")


class _CrRadiusKeepAliveServerStatus_Type(Integer32):
    """Custom type crRadiusKeepAliveServerStatus based on Integer32"""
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
        *(("other", 1),
          ("init", 2),
          ("active", 3),
          ("checkup", 4),
          ("dead", 5))
    )


_CrRadiusKeepAliveServerStatus_Type.__name__ = "Integer32"
_CrRadiusKeepAliveServerStatus_Object = MibTableColumn
crRadiusKeepAliveServerStatus = _CrRadiusKeepAliveServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 3, 1, 1),
    _CrRadiusKeepAliveServerStatus_Type()
)
crRadiusKeepAliveServerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crRadiusKeepAliveServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusKeepAliveServerStatus.setDescription("Indicates the current keep-alive status of the RADIUS server. other : none of the following. init : the server is in init state. active : the server is in active state. checkup: the server is in checkup state. dead : the server is in dead state. This object is only instantiated when the corresponding instance value of crRadiusServerRowStatus is 'active' and the object value of crRadiusKeepAliveEnabled is 'true'.")
_CrRadiusPortAutoInitialize_Type = TruthValue
_CrRadiusPortAutoInitialize_Object = MibScalar
crRadiusPortAutoInitialize = _CrRadiusPortAutoInitialize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 4),
    _CrRadiusPortAutoInitialize_Type()
)
crRadiusPortAutoInitialize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusPortAutoInitialize.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusPortAutoInitialize.setDescription("Specifies whether a port's state machines will be re- initialized if their state machines are in 'aaaFail' when a RADIUS server becomes available.")
_CrRadiusKeepAliveUserName_Type = SnmpAdminString
_CrRadiusKeepAliveUserName_Object = MibScalar
crRadiusKeepAliveUserName = _CrRadiusKeepAliveUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 5, 5),
    _CrRadiusKeepAliveUserName_Type()
)
crRadiusKeepAliveUserName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusKeepAliveUserName.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusKeepAliveUserName.setDescription("Specifies the user name used in keep-alive communication with RADIUS server.")
_CrRadiusServerNotifCntl_ObjectIdentity = ObjectIdentity
crRadiusServerNotifCntl = _CrRadiusServerNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 6)
)


class _CrRadiusServerRTTNormNotifEnable_Type(TruthValue):
    """Custom type crRadiusServerRTTNormNotifEnable based on TruthValue"""
    defaultValue = 2


_CrRadiusServerRTTNormNotifEnable_Type.__name__ = "TruthValue"
_CrRadiusServerRTTNormNotifEnable_Object = MibScalar
crRadiusServerRTTNormNotifEnable = _CrRadiusServerRTTNormNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 6, 1),
    _CrRadiusServerRTTNormNotifEnable_Type()
)
crRadiusServerRTTNormNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusServerRTTNormNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRTTNormNotifEnable.setDescription("This object is used to control the generation of crRadiusServerRTTNormNotif notification. A value of 'true' indicates that the notification will be generated when the current server round-trip time is less than or equal to crRadiusServerRTTThldNorm.")


class _CrRadiusServerRTTHiNotifEnable_Type(TruthValue):
    """Custom type crRadiusServerRTTHiNotifEnable based on TruthValue"""
    defaultValue = 2


_CrRadiusServerRTTHiNotifEnable_Type.__name__ = "TruthValue"
_CrRadiusServerRTTHiNotifEnable_Object = MibScalar
crRadiusServerRTTHiNotifEnable = _CrRadiusServerRTTHiNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 6, 2),
    _CrRadiusServerRTTHiNotifEnable_Type()
)
crRadiusServerRTTHiNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusServerRTTHiNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRTTHiNotifEnable.setDescription("This object is used to control the generation of crRadiusServerRTTHiNotif notification. A value of 'true' indicates that the notification will be generated when the current server round-trip time is greater than or equal to crRadiusServerRTTThldHi.")


class _CrRadiusServerRetransNormNotifEnable_Type(TruthValue):
    """Custom type crRadiusServerRetransNormNotifEnable based on TruthValue"""
    defaultValue = 2


_CrRadiusServerRetransNormNotifEnable_Type.__name__ = "TruthValue"
_CrRadiusServerRetransNormNotifEnable_Object = MibScalar
crRadiusServerRetransNormNotifEnable = _CrRadiusServerRetransNormNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 6, 3),
    _CrRadiusServerRetransNormNotifEnable_Type()
)
crRadiusServerRetransNormNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusServerRetransNormNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRetransNormNotifEnable.setDescription("This object is used to control the generation of crRadiusServerRetransNormNotif notification. A value of 'true' indicates that the notification will be generated when the current number of server retransmissions are less than or equal to crRadiusServerRetransThldNorm.")


class _CrRadiusServerRetransHiNotifEnable_Type(TruthValue):
    """Custom type crRadiusServerRetransHiNotifEnable based on TruthValue"""
    defaultValue = 2


_CrRadiusServerRetransHiNotifEnable_Type.__name__ = "TruthValue"
_CrRadiusServerRetransHiNotifEnable_Object = MibScalar
crRadiusServerRetransHiNotifEnable = _CrRadiusServerRetransHiNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 1, 6, 4),
    _CrRadiusServerRetransHiNotifEnable_Type()
)
crRadiusServerRetransHiNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crRadiusServerRetransHiNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    crRadiusServerRetransHiNotifEnable.setDescription("This object is used to control the generation of crRadiusServerRetransHiNotif notification. A value of 'true' indicates that the notification will be generated when the current number of server retransmissions are greater than or equal to crRadiusServerRetransThldHi.")
_CiscoRadiusMIBConformance_ObjectIdentity = ObjectIdentity
ciscoRadiusMIBConformance = _CiscoRadiusMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2)
)
_CiscoRadiusMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoRadiusMIBCompliances = _CiscoRadiusMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 1)
)
_CiscoRadiusMIBGroups_ObjectIdentity = ObjectIdentity
ciscoRadiusMIBGroups = _CiscoRadiusMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2)
)
_CiscoRadiusMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoRadiusMIBNotifications = _CiscoRadiusMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 3)
)

# Managed Objects groups

crmConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 1)
)
crmConfigurationGroup.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusLoginAuthentication"),
        ("CISCO-RADIUS-MIB", "crRadiusAuthKey"),
        ("CISCO-RADIUS-MIB", "crRadiusTimeout"),
        ("CISCO-RADIUS-MIB", "crRadiusRetransmits"),
        ("CISCO-RADIUS-MIB", "crRadiusDeadtime"),
        ("CISCO-RADIUS-MIB", "crRadiusAccountingLogMaxSize"),
        ("CISCO-RADIUS-MIB", "crRadiusAccountingMethod"),
        ("CISCO-RADIUS-MIB", "crRadiusServerTableMaxEntries"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAddrType"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAddr"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAuthPort"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAcctPort"),
        ("CISCO-RADIUS-MIB", "crRadiusServerKey"),
        ("CISCO-RADIUS-MIB", "crRadiusServerType"),
        ("CISCO-RADIUS-MIB", "crRadiusServerMode"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRowStatus"))
)
if mibBuilder.loadTexts:
    crmConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmConfigurationGroup.setDescription("A collection of objects for RADIUS configuration.")

crmAttributesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 2)
)
crmAttributesGroup.setObjects(
    ("CISCO-RADIUS-MIB", "crRadiusFramedIpAddrIncluded")
)
if mibBuilder.loadTexts:
    crmAttributesGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmAttributesGroup.setDescription("A collection of objects for RADIUS attributes configuration.")

crmVlanConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 3)
)
crmVlanConfigGroup.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusVlanAssignmentEnabled"),
        ("CISCO-RADIUS-MIB", "crVlanGroupVlansLow"),
        ("CISCO-RADIUS-MIB", "crVlanGroupVlansHigh"),
        ("CISCO-RADIUS-MIB", "crVlanGroupRowStatus"))
)
if mibBuilder.loadTexts:
    crmVlanConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmVlanConfigGroup.setDescription("A collection of objects for RADIUS Vlans assignment configuration.")

crmKeepAliveGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 4)
)
crmKeepAliveGroup.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusKeepAliveEnabled"),
        ("CISCO-RADIUS-MIB", "crRadiusKeepAliveInterval"),
        ("CISCO-RADIUS-MIB", "crRadiusKeepAliveServerStatus"))
)
if mibBuilder.loadTexts:
    crmKeepAliveGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmKeepAliveGroup.setDescription("A collection of objects for RADIUS keep-alive information.")

crmAutoInitializeConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 5)
)
crmAutoInitializeConfigGroup.setObjects(
    ("CISCO-RADIUS-MIB", "crRadiusPortAutoInitialize")
)
if mibBuilder.loadTexts:
    crmAutoInitializeConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmAutoInitializeConfigGroup.setDescription("A collection of objects for RADIUS auto initialize configuration.")

crmAttributesGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 6)
)
crmAttributesGroup2.setObjects(
    ("CISCO-RADIUS-MIB", "crRadiusFramedMtu")
)
if mibBuilder.loadTexts:
    crmAttributesGroup2.setStatus("current")
if mibBuilder.loadTexts:
    crmAttributesGroup2.setDescription("A collection of additional objects for RADIUS attributes configuration.")

crmRadiusKeepAliveUserGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 7)
)
crmRadiusKeepAliveUserGroup.setObjects(
    ("CISCO-RADIUS-MIB", "crRadiusKeepAliveUserName")
)
if mibBuilder.loadTexts:
    crmRadiusKeepAliveUserGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmRadiusKeepAliveUserGroup.setDescription("A collection of objects for RADIUS keep-alive user configuration.")

crmConfigurationGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 9)
)
crmConfigurationGroupSup1.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRTTThldNorm"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRTTThldHi"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRetransThldNorm"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRetransThldHi"))
)
if mibBuilder.loadTexts:
    crmConfigurationGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    crmConfigurationGroupSup1.setDescription("This group supplements crmConfigurationGroup, to configure the thresholds on the round-trip times and retransmission counts.")

crmRadiusServerNotifCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 10)
)
crmRadiusServerNotifCntlGroup.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRTTNormNotifEnable"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRTTHiNotifEnable"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRetransNormNotifEnable"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRetransHiNotifEnable"))
)
if mibBuilder.loadTexts:
    crmRadiusServerNotifCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    crmRadiusServerNotifCntlGroup.setDescription("This collection of objects control the generation of notifications related to RADIUS server.")


# Notification objects

crRadiusServerRTTNormNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 3, 1)
)
crRadiusServerRTTNormNotif.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRTTThldNorm"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAddr"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAuthPort"))
)
if mibBuilder.loadTexts:
    crRadiusServerRTTNormNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crRadiusServerRTTNormNotif.setDescription("This notification indicates that the current server round-trip time is less than or equal to crRadiusServerRTTThldNorm. Once sent, this notification will be disarmed until the round-trip time exceeds the value configured through crRadiusServerRTTThldHi.")

crRadiusServerRTTHiNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 3, 2)
)
crRadiusServerRTTHiNotif.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRTTThldHi"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAddr"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAuthPort"))
)
if mibBuilder.loadTexts:
    crRadiusServerRTTHiNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crRadiusServerRTTHiNotif.setDescription("This notification indicates that the current server round-trip time is greater than or equal to crRadiusServerRTTThldHi. Once sent, this notification will be disarmed until the round-trip time falls below the value configured through crRadiusServerRTTThldNorm.")

crRadiusServerRetransNormNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 3, 3)
)
crRadiusServerRetransNormNotif.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRetransThldNorm"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAddr"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAuthPort"))
)
if mibBuilder.loadTexts:
    crRadiusServerRetransNormNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crRadiusServerRetransNormNotif.setDescription("This notification indicates that the current number of server retransmissions are less than or equal to crRadiusServerRetransThldNorm. Once sent, this notification will be disarmed until the number of retransmissions exceed the value configured through crRadiusServerRetransThldHi.")

crRadiusServerRetransHiNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 3, 4)
)
crRadiusServerRetransHiNotif.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRetransThldHi"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAddr"),
        ("CISCO-RADIUS-MIB", "crRadiusServerAuthPort"))
)
if mibBuilder.loadTexts:
    crRadiusServerRetransHiNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crRadiusServerRetransHiNotif.setDescription("This notification indicates that the current number of server retransmissions are greater than or equal to crRadiusServerRetransThldHi. Once sent, this notification will be disarmed until the number of retransmissions falls below the value configured through crRadiusServerRetransThldNorm.")


# Notifications groups

crmRadiusServerNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 2, 8)
)
crmRadiusServerNotifGroup.setObjects(
      *(("CISCO-RADIUS-MIB", "crRadiusServerRTTNormNotif"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRTTHiNotif"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRetransNormNotif"),
        ("CISCO-RADIUS-MIB", "crRadiusServerRetransHiNotif"))
)
if mibBuilder.loadTexts:
    crmRadiusServerNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    crmRadiusServerNotifGroup.setDescription("This collection of notifications is used to monitor the responsiveness of the RADIUS server.")


# Agent capabilities


# Module compliance

ciscoRadiusMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 1, 1)
)
ciscoRadiusMIBCompliance.setObjects(
    ("CISCO-RADIUS-MIB", "crmConfigurationGroup")
)
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-RADIUS-MIB.")

ciscoRadiusMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 1, 2)
)
ciscoRadiusMIBCompliance2.setObjects(
      *(("CISCO-RADIUS-MIB", "crmConfigurationGroup"),
        ("CISCO-RADIUS-MIB", "crmAttributesGroup"),
        ("CISCO-RADIUS-MIB", "crmKeepAliveGroup"),
        ("CISCO-RADIUS-MIB", "crmAutoInitializeConfigGroup"),
        ("CISCO-RADIUS-MIB", "crmAttributesGroup2"))
)
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance2.setDescription("The compliance statement for entities which implement the CISCO-RADIUS-MIB.")

ciscoRadiusMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 1, 3)
)
ciscoRadiusMIBCompliance3.setObjects(
      *(("CISCO-RADIUS-MIB", "crmConfigurationGroup"),
        ("CISCO-RADIUS-MIB", "crmAttributesGroup"),
        ("CISCO-RADIUS-MIB", "crmKeepAliveGroup"),
        ("CISCO-RADIUS-MIB", "crmAutoInitializeConfigGroup"),
        ("CISCO-RADIUS-MIB", "crmAttributesGroup2"),
        ("CISCO-RADIUS-MIB", "crmVlanConfigGroup"),
        ("CISCO-RADIUS-MIB", "crmRadiusKeepAliveUserGroup"))
)
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance3.setDescription("The compliance statement for entities which implement the CISCO-RADIUS-MIB.")

ciscoRadiusMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 288, 2, 1, 4)
)
ciscoRadiusMIBCompliance4.setObjects(
      *(("CISCO-RADIUS-MIB", "crmConfigurationGroup"),
        ("CISCO-RADIUS-MIB", "crmConfigurationGroupSup1"),
        ("CISCO-RADIUS-MIB", "crmRadiusServerNotifGroup"),
        ("CISCO-RADIUS-MIB", "crmRadiusServerNotifCntlGroup"),
        ("CISCO-RADIUS-MIB", "crmAttributesGroup"),
        ("CISCO-RADIUS-MIB", "crmKeepAliveGroup"),
        ("CISCO-RADIUS-MIB", "crmAutoInitializeConfigGroup"),
        ("CISCO-RADIUS-MIB", "crmAttributesGroup2"),
        ("CISCO-RADIUS-MIB", "crmVlanConfigGroup"),
        ("CISCO-RADIUS-MIB", "crmRadiusKeepAliveUserGroup"))
)
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRadiusMIBCompliance4.setDescription("The compliance statement for entities which implement the CISCO-RADIUS-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RADIUS-MIB",
    **{"CiscoRadiusAuthKey": CiscoRadiusAuthKey,
       "CiscoRadiusRoundTripTimePercent": CiscoRadiusRoundTripTimePercent,
       "CiscoRadiusRetransPercent": CiscoRadiusRetransPercent,
       "ciscoRadiusMIB": ciscoRadiusMIB,
       "ciscoRadiusMIBObjects": ciscoRadiusMIBObjects,
       "crRadiusGenericConfig": crRadiusGenericConfig,
       "crRadiusLoginAuthentication": crRadiusLoginAuthentication,
       "crRadiusDeadtime": crRadiusDeadtime,
       "crRadiusAuthKey": crRadiusAuthKey,
       "crRadiusTimeout": crRadiusTimeout,
       "crRadiusRetransmits": crRadiusRetransmits,
       "crRadiusAccountingLogMaxSize": crRadiusAccountingLogMaxSize,
       "crRadiusAccountingMethod": crRadiusAccountingMethod,
       "crRadiusServerConfig": crRadiusServerConfig,
       "crRadiusServerTableMaxEntries": crRadiusServerTableMaxEntries,
       "crRadiusServerTable": crRadiusServerTable,
       "crRadiusServerEntry": crRadiusServerEntry,
       "crRadiusServerIndex": crRadiusServerIndex,
       "crRadiusServerAddrType": crRadiusServerAddrType,
       "crRadiusServerAddr": crRadiusServerAddr,
       "crRadiusServerAuthPort": crRadiusServerAuthPort,
       "crRadiusServerAcctPort": crRadiusServerAcctPort,
       "crRadiusServerKey": crRadiusServerKey,
       "crRadiusServerType": crRadiusServerType,
       "crRadiusServerMode": crRadiusServerMode,
       "crRadiusServerRowStatus": crRadiusServerRowStatus,
       "crRadiusServerRTTThldNorm": crRadiusServerRTTThldNorm,
       "crRadiusServerRTTThldHi": crRadiusServerRTTThldHi,
       "crRadiusServerRetransThldNorm": crRadiusServerRetransThldNorm,
       "crRadiusServerRetransThldHi": crRadiusServerRetransThldHi,
       "crRadiusAttributesConfig": crRadiusAttributesConfig,
       "crRadiusFramedIpAddrIncluded": crRadiusFramedIpAddrIncluded,
       "crRadiusFramedMtu": crRadiusFramedMtu,
       "crRadiusVlanConfigGroup": crRadiusVlanConfigGroup,
       "crRadiusVlanAssignmentEnabled": crRadiusVlanAssignmentEnabled,
       "crVlanGroupTable": crVlanGroupTable,
       "crVlanGroupEntry": crVlanGroupEntry,
       "crVlanGroupName": crVlanGroupName,
       "crVlanGroupVlansLow": crVlanGroupVlansLow,
       "crVlanGroupVlansHigh": crVlanGroupVlansHigh,
       "crVlanGroupRowStatus": crVlanGroupRowStatus,
       "crRadiusKeepAliveConfig": crRadiusKeepAliveConfig,
       "crRadiusKeepAliveEnabled": crRadiusKeepAliveEnabled,
       "crRadiusKeepAliveInterval": crRadiusKeepAliveInterval,
       "crRadiusKeepAliveServerTable": crRadiusKeepAliveServerTable,
       "crRadiusKeepAliveServerEntry": crRadiusKeepAliveServerEntry,
       "crRadiusKeepAliveServerStatus": crRadiusKeepAliveServerStatus,
       "crRadiusPortAutoInitialize": crRadiusPortAutoInitialize,
       "crRadiusKeepAliveUserName": crRadiusKeepAliveUserName,
       "crRadiusServerNotifCntl": crRadiusServerNotifCntl,
       "crRadiusServerRTTNormNotifEnable": crRadiusServerRTTNormNotifEnable,
       "crRadiusServerRTTHiNotifEnable": crRadiusServerRTTHiNotifEnable,
       "crRadiusServerRetransNormNotifEnable": crRadiusServerRetransNormNotifEnable,
       "crRadiusServerRetransHiNotifEnable": crRadiusServerRetransHiNotifEnable,
       "ciscoRadiusMIBConformance": ciscoRadiusMIBConformance,
       "ciscoRadiusMIBCompliances": ciscoRadiusMIBCompliances,
       "ciscoRadiusMIBCompliance": ciscoRadiusMIBCompliance,
       "ciscoRadiusMIBCompliance2": ciscoRadiusMIBCompliance2,
       "ciscoRadiusMIBCompliance3": ciscoRadiusMIBCompliance3,
       "ciscoRadiusMIBCompliance4": ciscoRadiusMIBCompliance4,
       "ciscoRadiusMIBGroups": ciscoRadiusMIBGroups,
       "crmConfigurationGroup": crmConfigurationGroup,
       "crmAttributesGroup": crmAttributesGroup,
       "crmVlanConfigGroup": crmVlanConfigGroup,
       "crmKeepAliveGroup": crmKeepAliveGroup,
       "crmAutoInitializeConfigGroup": crmAutoInitializeConfigGroup,
       "crmAttributesGroup2": crmAttributesGroup2,
       "crmRadiusKeepAliveUserGroup": crmRadiusKeepAliveUserGroup,
       "crmRadiusServerNotifGroup": crmRadiusServerNotifGroup,
       "crmConfigurationGroupSup1": crmConfigurationGroupSup1,
       "crmRadiusServerNotifCntlGroup": crmRadiusServerNotifCntlGroup,
       "ciscoRadiusMIBNotifications": ciscoRadiusMIBNotifications,
       "crRadiusServerRTTNormNotif": crRadiusServerRTTNormNotif,
       "crRadiusServerRTTHiNotif": crRadiusServerRTTHiNotif,
       "crRadiusServerRetransNormNotif": crRadiusServerRetransNormNotif,
       "crRadiusServerRetransHiNotif": crRadiusServerRetransHiNotif}
)
