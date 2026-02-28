# SNMP MIB module (CISCO-IETF-MEGACO-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-MEGACO-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:50 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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

(AutonomousType,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TestAndIncr,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr",
    "TimeStamp")


# MODULE-IDENTITY

ciscoIetfMegacoMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999)
)
if mibBuilder.loadTexts:
    ciscoIetfMegacoMIB.setRevisions(
        ("2003-04-28 12:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfMegacoMIB.setLastUpdated("200304281200Z")
if mibBuilder.loadTexts:
    ciscoIetfMegacoMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfMegacoMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfMegacoMIB.setDescription("This MIB module is based on the Internet Draft draft-ietf-megaco-mib-05.txt. It defines the attributes of Megaco protocol. Reference: ITU H.248 (Rev. COM16-107).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CMediaGatewayId(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Possible Media Gateway Id that can be used to identify any media gateway uniquely"


class CMediaGatewayLinkId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Possible Media Gateway Link Id that can be used to identify any media gateway link uniquely"


class CMediaGatewayTermId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Possible Termination Id that can be used to identify any media gateway termination uniquely"


# MIB Managed Objects in the order of their OIDs

_CiscoIetfMegacoMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIetfMegacoMIBNotifs = _CiscoIetfMegacoMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 0)
)
_CiscoIetfMegacoMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfMegacoMIBObjects = _CiscoIetfMegacoMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1)
)
_CmedConfiguration_ObjectIdentity = ObjectIdentity
cmedConfiguration = _CmedConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1)
)
_CmedLinkIdTable_Object = MibTable
cmedLinkIdTable = _CmedLinkIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmedLinkIdTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedLinkIdTable.setDescription("This table contains a nextLinkId for each Gateway. It provides the manager with the nextLinkId for use in creating new Gateway Table Entries.")
_CmedLinkIdEntry_Object = MibTableRow
cmedLinkIdEntry = _CmedLinkIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 1, 1)
)
cmedLinkIdEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
)
if mibBuilder.loadTexts:
    cmedLinkIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedLinkIdEntry.setDescription("This table contains the NextLinkId for this Gateway and is indexed by mediaGatewayId.")
_CmedNextLinkId_Type = TestAndIncr
_CmedNextLinkId_Object = MibTableColumn
cmedNextLinkId = _CmedNextLinkId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 1, 1, 1),
    _CmedNextLinkId_Type()
)
cmedNextLinkId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmedNextLinkId.setStatus("current")
if mibBuilder.loadTexts:
    cmedNextLinkId.setDescription("The Next Value for a cmedGatewayLinkId. Assists the manager in selecting a value for cmedGatewayLinkId. Using the TestAndIncr syntax, A Manager will 'lock' this variable, ensuring single access.")
_CmedGatewayConfigTable_Object = MibTable
cmedGatewayConfigTable = _CmedGatewayConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cmedGatewayConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayConfigTable.setDescription("A list of cmedGatewayConfigEntry objects.")
_CmedGatewayConfigEntry_Object = MibTableRow
cmedGatewayConfigEntry = _CmedGatewayConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1)
)
cmedGatewayConfigEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayLinkId"),
)
if mibBuilder.loadTexts:
    cmedGatewayConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayConfigEntry.setDescription("Entry holding configuration information about a group of Media Gateway Controllers sharing the same signaling link.")
_CmedGatewayId_Type = CMediaGatewayId
_CmedGatewayId_Object = MibTableColumn
cmedGatewayId = _CmedGatewayId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 1),
    _CmedGatewayId_Type()
)
cmedGatewayId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmedGatewayId.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayId.setDescription("The unique Media Gateway Id which identifies this media gateway")
_CmedGatewayLinkId_Type = CMediaGatewayLinkId
_CmedGatewayLinkId_Object = MibTableColumn
cmedGatewayLinkId = _CmedGatewayLinkId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 2),
    _CmedGatewayLinkId_Type()
)
cmedGatewayLinkId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmedGatewayLinkId.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayLinkId.setDescription("The unique link id which identifies the signaling link that this gateway uses to communicate with the Gateway Controllers to form an H.248 association.")


class _CmedGatewayLinkName_Type(SnmpAdminString):
    """Custom type cmedGatewayLinkName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CmedGatewayLinkName_Type.__name__ = "SnmpAdminString"
_CmedGatewayLinkName_Object = MibTableColumn
cmedGatewayLinkName = _CmedGatewayLinkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 3),
    _CmedGatewayLinkName_Type()
)
cmedGatewayLinkName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayLinkName.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayLinkName.setDescription("A descriptive name of this signaling link / media gateway combination")
_CmedGatewayIPAddress_Type = IpAddress
_CmedGatewayIPAddress_Object = MibTableColumn
cmedGatewayIPAddress = _CmedGatewayIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 4),
    _CmedGatewayIPAddress_Type()
)
cmedGatewayIPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayIPAddress.setDescription("The IP address that the Media Gateway Controller will use to communicate with the Media Gateway. This object reflects the IP address over control PVC that user configures in cMediaGwIpConfigTable. The value 0.0.0.0 is returned if the entry is invalid.")


class _CmedGatewayPort_Type(Integer32):
    """Custom type cmedGatewayPort based on Integer32"""
    defaultValue = 2944

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CmedGatewayPort_Type.__name__ = "Integer32"
_CmedGatewayPort_Object = MibTableColumn
cmedGatewayPort = _CmedGatewayPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 5),
    _CmedGatewayPort_Type()
)
cmedGatewayPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayPort.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayPort.setDescription("TCP/UDP port number that the Media Gateway Controller will use to communicate with the Media Gateway. The value 0 is returned if the entry is invalid.")


class _CmedGatewayEncodingScheme_Type(Integer32):
    """Custom type cmedGatewayEncodingScheme based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("text", 1),
          ("binary", 2))
    )


_CmedGatewayEncodingScheme_Type.__name__ = "Integer32"
_CmedGatewayEncodingScheme_Object = MibTableColumn
cmedGatewayEncodingScheme = _CmedGatewayEncodingScheme_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 6),
    _CmedGatewayEncodingScheme_Type()
)
cmedGatewayEncodingScheme.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayEncodingScheme.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayEncodingScheme.setDescription("The encoding scheme that would be used to encode the H.248 messages that are sent/received to/from the gateway controller")


class _CmedGatewayProtocol_Type(Integer32):
    """Custom type cmedGatewayProtocol based on Integer32"""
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
        *(("notApplicable", 1),
          ("other", 2),
          ("dss1Ip", 3),
          ("ipdc", 4),
          ("megacov1", 5),
          ("megacov2", 6),
          ("mgcp", 7))
    )


_CmedGatewayProtocol_Type.__name__ = "Integer32"
_CmedGatewayProtocol_Object = MibTableColumn
cmedGatewayProtocol = _CmedGatewayProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 7),
    _CmedGatewayProtocol_Type()
)
cmedGatewayProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayProtocol.setDescription("Type of the control protocol in use notApplicable (1) - other (2) - Other (none from the list below) dss1-ip (3) - Q931+ ipdc (4) - IPDC megacov1 (5) - MEGACO/H.248 Version 1 megacov2 (6) - MEGACO/H.248 Version 2 mgcp (7) - MGCP ")


class _CmedGatewaySigTptProtocol_Type(Integer32):
    """Custom type cmedGatewaySigTptProtocol based on Integer32"""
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
        *(("tcp", 1),
          ("udp", 2),
          ("sctp", 3),
          ("other", 4))
    )


_CmedGatewaySigTptProtocol_Type.__name__ = "Integer32"
_CmedGatewaySigTptProtocol_Object = MibTableColumn
cmedGatewaySigTptProtocol = _CmedGatewaySigTptProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 8),
    _CmedGatewaySigTptProtocol_Type()
)
cmedGatewaySigTptProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewaySigTptProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewaySigTptProtocol.setDescription("Type of the transport protocol that is being used to transport the H.248 signaling traffic")


class _CmedGatewayAdminStatus_Type(Integer32):
    """Custom type cmedGatewayAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_CmedGatewayAdminStatus_Type.__name__ = "Integer32"
_CmedGatewayAdminStatus_Object = MibTableColumn
cmedGatewayAdminStatus = _CmedGatewayAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 9),
    _CmedGatewayAdminStatus_Type()
)
cmedGatewayAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayAdminStatus.setDescription("The desired state of the gateway. The testing(3) state indicates that no signaling packets can be passed. When a managed system initializes, all gateways start with cmedGatewayAdminStatus in the down(2) state. As a result of either explicit management action or per configuration information retained by the managed system, cmedGatewayAdminStatus is then changed to either the up(1) or testing(3) states (or remains in the down(2) state).")


class _CmedGatewayOperStatus_Type(Integer32):
    """Custom type cmedGatewayOperStatus based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4))
    )


_CmedGatewayOperStatus_Type.__name__ = "Integer32"
_CmedGatewayOperStatus_Object = MibTableColumn
cmedGatewayOperStatus = _CmedGatewayOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 10),
    _CmedGatewayOperStatus_Type()
)
cmedGatewayOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedGatewayOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayOperStatus.setDescription("The current operational state of the gateway. up (1) - ready to communicate with MGC down (2) testing(3) - in some test mode unknown(4) - status can not be determined for some reason. The testing(3) state indicates that no signaling packets can be passed. If cmedGatewayAdminStatus is down(2) then cmedGatewayOperStatus should be down(2). If cmedGatewayAdminStatus is changed to up(1) then cmedGatewayOperStatus should change to up(1) if the gateway is ready to transmit and receive signaling traffic; it should remain in the down(2) state if and only if there is a fault that prevents it from going to the up(1) state")
_CmedGatewayLastStatusChange_Type = TimeStamp
_CmedGatewayLastStatusChange_Object = MibTableColumn
cmedGatewayLastStatusChange = _CmedGatewayLastStatusChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 11),
    _CmedGatewayLastStatusChange_Type()
)
cmedGatewayLastStatusChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedGatewayLastStatusChange.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayLastStatusChange.setDescription("The value of sysUpTime at the time the associated link entered its current operational status. If the current status was entered prior to the last re-initialization of the local network management subsystem, then this object contains a zero value.")


class _CmedGatewayResetStatistics_Type(Integer32):
    """Custom type cmedGatewayResetStatistics based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("other", 2),
          ("reset", 3))
    )


_CmedGatewayResetStatistics_Type.__name__ = "Integer32"
_CmedGatewayResetStatistics_Object = MibTableColumn
cmedGatewayResetStatistics = _CmedGatewayResetStatistics_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 12),
    _CmedGatewayResetStatistics_Type()
)
cmedGatewayResetStatistics.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayResetStatistics.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayResetStatistics.setDescription("This object can be used to reset all statistics collected for this media gateway link so far. Statistics will be reset when the object is SET to 'reset'. Upon reset, the agent changes the value of this object to 'notApplicable'.")
_CmedGatewayRowStatus_Type = RowStatus
_CmedGatewayRowStatus_Object = MibTableColumn
cmedGatewayRowStatus = _CmedGatewayRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 2, 1, 13),
    _CmedGatewayRowStatus_Type()
)
cmedGatewayRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedGatewayRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayRowStatus.setDescription("This is used to create new rows, modify existing rows and to delete existing rows.")
_CmedGwyControllerTable_Object = MibTable
cmedGwyControllerTable = _CmedGwyControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cmedGwyControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerTable.setDescription("List of the Media Gateway Controllers that are managed in the network")
_CmedGwyControllerEntry_Object = MibTableRow
cmedGwyControllerEntry = _CmedGwyControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3, 1)
)
cmedGwyControllerEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayLinkId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGwyControllerId"),
)
if mibBuilder.loadTexts:
    cmedGwyControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerEntry.setDescription("Entry holding information about an individual Media Gateway Controller.")


class _CmedGwyControllerId_Type(Unsigned32):
    """Custom type cmedGwyControllerId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CmedGwyControllerId_Type.__name__ = "Unsigned32"
_CmedGwyControllerId_Object = MibTableColumn
cmedGwyControllerId = _CmedGwyControllerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3, 1, 1),
    _CmedGwyControllerId_Type()
)
cmedGwyControllerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmedGwyControllerId.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerId.setDescription("An unique identification number that is assigned to the gateway controller by the manager")
_CmedGwyControllerIPAddress_Type = IpAddress
_CmedGwyControllerIPAddress_Object = MibTableColumn
cmedGwyControllerIPAddress = _CmedGwyControllerIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3, 1, 2),
    _CmedGwyControllerIPAddress_Type()
)
cmedGwyControllerIPAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmedGwyControllerIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerIPAddress.setDescription("The IP address of the Media Gateway Controller. The value 0.0.0.0 is returned if the entry is invalid.")


class _CmedGwyControllerPort_Type(Integer32):
    """Custom type cmedGwyControllerPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CmedGwyControllerPort_Type.__name__ = "Integer32"
_CmedGwyControllerPort_Object = MibTableColumn
cmedGwyControllerPort = _CmedGwyControllerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3, 1, 3),
    _CmedGwyControllerPort_Type()
)
cmedGwyControllerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmedGwyControllerPort.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerPort.setDescription("TCP port of the Media Gateway Controller. The value 0 is returned if the entry is invalid.")


class _CmedGwyControllerAdminStatus_Type(Integer32):
    """Custom type cmedGwyControllerAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_CmedGwyControllerAdminStatus_Type.__name__ = "Integer32"
_CmedGwyControllerAdminStatus_Object = MibTableColumn
cmedGwyControllerAdminStatus = _CmedGwyControllerAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3, 1, 4),
    _CmedGwyControllerAdminStatus_Type()
)
cmedGwyControllerAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmedGwyControllerAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerAdminStatus.setDescription("The desired state of the gateway. The testing(3) state indicates that no signaling packets can be passed. When a managed system initializes, all gateways start with cmedGwyControllerAdminStatus in the down(2) state. As a result of either explicit management action or per configuration information retained by the managed system, cmedGwyControllerAdminStatus is then changed to either the up(1) or testing(3) states (or remains in the down(2) state).")


class _CmedGwyControllerOperStatus_Type(Integer32):
    """Custom type cmedGwyControllerOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("standby", 3))
    )


_CmedGwyControllerOperStatus_Type.__name__ = "Integer32"
_CmedGwyControllerOperStatus_Object = MibTableColumn
cmedGwyControllerOperStatus = _CmedGwyControllerOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 1, 3, 1, 5),
    _CmedGwyControllerOperStatus_Type()
)
cmedGwyControllerOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedGwyControllerOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerOperStatus.setDescription("The current operational state of the gateway controller. The standby(3) state indicates that it is in the standby mode and no signaling packets can be passed. If cmedGwyControllerAdminStatus is down(2) then cmedGwyControllerOperStatus should be down(2). If cmedGwyControllerAdminStatus is changed to up(1), then cmedGwyControllerOperStatus should change to up(1). If the gateway controller is ready to transmit and receive signaling traffic; it should remain in the down(2) state if and only if there is a fault that prevents it from going to the up(1) state")
_CmedStatistics_ObjectIdentity = ObjectIdentity
cmedStatistics = _CmedStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2)
)
_CmedGatewayStatsTable_Object = MibTable
cmedGatewayStatsTable = _CmedGatewayStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cmedGatewayStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayStatsTable.setDescription("A list of mediaGatewayTableEntry objects.")
_CmedGatewayStatsEntry_Object = MibTableRow
cmedGatewayStatsEntry = _CmedGatewayStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1)
)
cmedGatewayStatsEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayLinkId"),
)
if mibBuilder.loadTexts:
    cmedGatewayStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedGatewayStatsEntry.setDescription("Entry holding statistics about a group of media Gateway/signaling link pair ")
_CmedNumInMessages_Type = Counter32
_CmedNumInMessages_Object = MibTableColumn
cmedNumInMessages = _CmedNumInMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 1),
    _CmedNumInMessages_Type()
)
cmedNumInMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedNumInMessages.setStatus("current")
if mibBuilder.loadTexts:
    cmedNumInMessages.setDescription("Total number of messages received on the link.")
_CmedNumInOctets_Type = Counter32
_CmedNumInOctets_Object = MibTableColumn
cmedNumInOctets = _CmedNumInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 2),
    _CmedNumInOctets_Type()
)
cmedNumInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedNumInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cmedNumInOctets.setDescription("Total number of octets received on the link.")
_CmedNumOutMessages_Type = Counter32
_CmedNumOutMessages_Object = MibTableColumn
cmedNumOutMessages = _CmedNumOutMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 3),
    _CmedNumOutMessages_Type()
)
cmedNumOutMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedNumOutMessages.setStatus("current")
if mibBuilder.loadTexts:
    cmedNumOutMessages.setDescription("Total number of messages sent on the link.")
_CmedNumOutOctets_Type = Counter32
_CmedNumOutOctets_Object = MibTableColumn
cmedNumOutOctets = _CmedNumOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 4),
    _CmedNumOutOctets_Type()
)
cmedNumOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedNumOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cmedNumOutOctets.setDescription("Total number of octets sent on the link.")
_CmedNumErrors_Type = Counter32
_CmedNumErrors_Object = MibTableColumn
cmedNumErrors = _CmedNumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 5),
    _CmedNumErrors_Type()
)
cmedNumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedNumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmedNumErrors.setDescription("Total number of signaling-level errors encountered. Includes, but is not limited to, number of bad messages received, number of failures to sent a message and number of other errors.")
_CmedNumTimerRecovery_Type = Counter32
_CmedNumTimerRecovery_Object = MibTableColumn
cmedNumTimerRecovery = _CmedNumTimerRecovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 6),
    _CmedNumTimerRecovery_Type()
)
cmedNumTimerRecovery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedNumTimerRecovery.setStatus("current")
if mibBuilder.loadTexts:
    cmedNumTimerRecovery.setDescription("Total Number of timer recovery events since the statistics was last reset. This reflects all protocol timers that are supported (For H.248, T - start timer, S - short timer, L - long timer, and Z - long duration timer etc)")
_CmedTransportNumLosses_Type = Counter32
_CmedTransportNumLosses_Object = MibTableColumn
cmedTransportNumLosses = _CmedTransportNumLosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 7),
    _CmedTransportNumLosses_Type()
)
cmedTransportNumLosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedTransportNumLosses.setStatus("current")
if mibBuilder.loadTexts:
    cmedTransportNumLosses.setDescription("Number of times a transport link was lost (excluding switch-over cases). A link loss is defined as loss of communication with the entity (MGC) due to hardware/transient problems in the interface or other related hardware/software")
_CmedTransportNumSwitchover_Type = Counter32
_CmedTransportNumSwitchover_Object = MibTableColumn
cmedTransportNumSwitchover = _CmedTransportNumSwitchover_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 8),
    _CmedTransportNumSwitchover_Type()
)
cmedTransportNumSwitchover.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedTransportNumSwitchover.setStatus("current")
if mibBuilder.loadTexts:
    cmedTransportNumSwitchover.setDescription("Number of times when the signaling was switched over to an alternative link. This includes switchover due to the Handoffs initiated by the gateway controllers")
_CmedTransportTotalNumAlarms_Type = Counter32
_CmedTransportTotalNumAlarms_Object = MibTableColumn
cmedTransportTotalNumAlarms = _CmedTransportTotalNumAlarms_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 9),
    _CmedTransportTotalNumAlarms_Type()
)
cmedTransportTotalNumAlarms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedTransportTotalNumAlarms.setStatus("current")
if mibBuilder.loadTexts:
    cmedTransportTotalNumAlarms.setDescription("Total number of all alarms issued for the transport layer.")


class _CmedTransportLastEvent_Type(Integer32):
    """Custom type cmedTransportLastEvent based on Integer32"""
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
        *(("notApplicable", 1),
          ("other", 2),
          ("linkUp", 3),
          ("linkLoss", 4),
          ("persistentError", 5),
          ("linkShutdown", 6),
          ("switchOver", 7))
    )


_CmedTransportLastEvent_Type.__name__ = "Integer32"
_CmedTransportLastEvent_Object = MibTableColumn
cmedTransportLastEvent = _CmedTransportLastEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 10),
    _CmedTransportLastEvent_Type()
)
cmedTransportLastEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedTransportLastEvent.setStatus("current")
if mibBuilder.loadTexts:
    cmedTransportLastEvent.setDescription("Last event reported by the transport layer. notApplicable (1) - Invalid/unknown. other (2) - None from the list below. linkUp (3) - Transport link is up. linkLoss (4) - Transport link loss. persistentError (5) - No link - persistent error. linkShutdown (6) - Link is shut down. switchOver (7) - Fail-over.")
_CmedTransportLastEventTime_Type = TimeStamp
_CmedTransportLastEventTime_Object = MibTableColumn
cmedTransportLastEventTime = _CmedTransportLastEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 11),
    _CmedTransportLastEventTime_Type()
)
cmedTransportLastEventTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedTransportLastEventTime.setStatus("current")
if mibBuilder.loadTexts:
    cmedTransportLastEventTime.setDescription("The value of sysUpTime at the time when the event specified by cmedTransportLastEvent occurred. If the last event occurred prior to the last re-initialization of the local network management subsystem, then this object contains a zero value.")
_CmedLastStatisticsReset_Type = TimeStamp
_CmedLastStatisticsReset_Object = MibTableColumn
cmedLastStatisticsReset = _CmedLastStatisticsReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 2, 1, 1, 12),
    _CmedLastStatisticsReset_Type()
)
cmedLastStatisticsReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedLastStatisticsReset.setStatus("current")
if mibBuilder.loadTexts:
    cmedLastStatisticsReset.setDescription("The value of sysUpTime at the time when the statistics were reset. If the reset occurred prior to the last re-initialization of the local network management subsystem, this object contains a zero value.")
_CmedConnections_ObjectIdentity = ObjectIdentity
cmedConnections = _CmedConnections_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3)
)
_CmedTermIdTable_Object = MibTable
cmedTermIdTable = _CmedTermIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cmedTermIdTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermIdTable.setDescription("This table contains a nextTerminationId for each Gateway. It provides the manager with the nextTerminationId for use in creating a new TerminationsTable Entry.")
_CmedTermIdEntry_Object = MibTableRow
cmedTermIdEntry = _CmedTermIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 1, 1)
)
cmedTermIdEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
)
if mibBuilder.loadTexts:
    cmedTermIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermIdEntry.setDescription("This table contains a nextTerminationId for each Gateway, and is indexed by mediaGatewayId.")
_CmedNextTerminationId_Type = TestAndIncr
_CmedNextTerminationId_Object = MibTableColumn
cmedNextTerminationId = _CmedNextTerminationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 1, 1, 1),
    _CmedNextTerminationId_Type()
)
cmedNextTerminationId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmedNextTerminationId.setStatus("current")
if mibBuilder.loadTexts:
    cmedNextTerminationId.setDescription("The Next Value for a MediaGateway TerminationId. Assists the manager in selecting a value for cmedTermId. Using the TestAndIncr syntax, A Manager will 'lock' this variable, ensuring single access.")
_CmedTerminationsTable_Object = MibTable
cmedTerminationsTable = _CmedTerminationsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cmedTerminationsTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedTerminationsTable.setDescription("This table contains information about terminations in a media gateway. It is a list of terminations. The number of entries equals to the total number of terminations for all contexts in a gateway.")
_CmedTerminationsEntry_Object = MibTableRow
cmedTerminationsEntry = _CmedTerminationsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1)
)
cmedTerminationsEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedTermId"),
)
if mibBuilder.loadTexts:
    cmedTerminationsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedTerminationsEntry.setDescription("It contains objects that describe a termination.")
_CmedTermId_Type = CMediaGatewayTermId
_CmedTermId_Object = MibTableColumn
cmedTermId = _CmedTermId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 1),
    _CmedTermId_Type()
)
cmedTermId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmedTermId.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermId.setDescription("An unique identification number that is assigned to the termination by a media gateway. This is the TerminationId that would be used in the protocol messages that are sent from the gateway")


class _CmedTermName_Type(SnmpAdminString):
    """Custom type cmedTermName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CmedTermName_Type.__name__ = "SnmpAdminString"
_CmedTermName_Object = MibTableColumn
cmedTermName = _CmedTermName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 2),
    _CmedTermName_Type()
)
cmedTermName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedTermName.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermName.setDescription("A descriptive name that would describe this termination and its use. For example, 'emergency-ds0-1' indicating that this termination is reserved as an emergency DS0 channel")


class _CmedTermAdminStatus_Type(Integer32):
    """Custom type cmedTermAdminStatus based on Integer32"""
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
          ("testing", 3))
    )


_CmedTermAdminStatus_Type.__name__ = "Integer32"
_CmedTermAdminStatus_Object = MibTableColumn
cmedTermAdminStatus = _CmedTermAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 3),
    _CmedTermAdminStatus_Type()
)
cmedTermAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedTermAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermAdminStatus.setDescription("The desired state of the termination. The testing(3) state indicates that no connections can be created for this termination. When a managed system initializes, all terminations start with cmedTermAdminStatus in the outOfService(2) state. As a result of either explicit management action or per configuration information retained by the managed system, cmedTermAdminStatus is then changed to either the inService(1) or testing(3) states (or remains in the outOfService(2) state).")


class _CmedTermOperStatus_Type(Integer32):
    """Custom type cmedTermOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_CmedTermOperStatus_Type.__name__ = "Integer32"
_CmedTermOperStatus_Object = MibTableColumn
cmedTermOperStatus = _CmedTermOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 4),
    _CmedTermOperStatus_Type()
)
cmedTermOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmedTermOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermOperStatus.setDescription("The current operational state of the termination. The testing(3) state indicates that it is in the testing mode and no connections can be created on it. If cmedTermAdminStatus is outOfService(2) then cmedTermOperStatus should be down(2). If cmedTermAdminStatus is changed to up(1) then cmedTermOperStatus should change to up (1) and the termination is ready to accept connections; it should remain in the down(2) state if and only if there is a fault that prevents it from going to the up(1) state")
_CmedTermInterfaceIdentifier_Type = InterfaceIndex
_CmedTermInterfaceIdentifier_Object = MibTableColumn
cmedTermInterfaceIdentifier = _CmedTermInterfaceIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 5),
    _CmedTermInterfaceIdentifier_Type()
)
cmedTermInterfaceIdentifier.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedTermInterfaceIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermInterfaceIdentifier.setDescription("A number that uniquely identifies the interface in the physical gateway. This is the ifIndex in the ifTable, that this termination would be using to communicate to other gateways")


class _CmedTermPropertyProfileId_Type(Unsigned32):
    """Custom type cmedTermPropertyProfileId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CmedTermPropertyProfileId_Type.__name__ = "Unsigned32"
_CmedTermPropertyProfileId_Object = MibTableColumn
cmedTermPropertyProfileId = _CmedTermPropertyProfileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 6),
    _CmedTermPropertyProfileId_Type()
)
cmedTermPropertyProfileId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedTermPropertyProfileId.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermPropertyProfileId.setDescription("This determines the profile of the termination which determines what kind of capabilities this termination has. This is an index into the cmedPropertyProfileTable which identifies all the profile that are available")
_CmedTermRowStatus_Type = RowStatus
_CmedTermRowStatus_Object = MibTableColumn
cmedTermRowStatus = _CmedTermRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 2, 1, 7),
    _CmedTermRowStatus_Type()
)
cmedTermRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedTermRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermRowStatus.setDescription("This is used to create new rows in this table, Modify existing rows, and to delete existing rows.")
_CmedPropertyProfileTable_Object = MibTable
cmedPropertyProfileTable = _CmedPropertyProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cmedPropertyProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cmedPropertyProfileTable.setDescription("This table contains a list of the properties supported in a Profile. A Manager builds a Profile of properties, then ties each termination to a defined profile")
_CmedPropertyProfileEntry_Object = MibTableRow
cmedPropertyProfileEntry = _CmedPropertyProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 3, 1)
)
cmedPropertyProfileEntry.setIndexNames(
    (0, "CISCO-IETF-MEGACO-MIB", "cmedGatewayId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedPropertyProfileId"),
    (0, "CISCO-IETF-MEGACO-MIB", "cmedPropertyProfileIndex"),
)
if mibBuilder.loadTexts:
    cmedPropertyProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmedPropertyProfileEntry.setDescription("Each row represents a default property of the Property Profile N-entries per mediaGatewayId/PropertyId, one entry per property.")


class _CmedPropertyProfileId_Type(Unsigned32):
    """Custom type cmedPropertyProfileId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CmedPropertyProfileId_Type.__name__ = "Unsigned32"
_CmedPropertyProfileId_Object = MibTableColumn
cmedPropertyProfileId = _CmedPropertyProfileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 3, 1, 1),
    _CmedPropertyProfileId_Type()
)
cmedPropertyProfileId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmedPropertyProfileId.setStatus("current")
if mibBuilder.loadTexts:
    cmedPropertyProfileId.setDescription("This PropertyProfile Identifier uniquely identifies this set of properties. This is the value each termination would refer, when they would like to support all the properties in this profile")


class _CmedPropertyProfileIndex_Type(Unsigned32):
    """Custom type cmedPropertyProfileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CmedPropertyProfileIndex_Type.__name__ = "Unsigned32"
_CmedPropertyProfileIndex_Object = MibTableColumn
cmedPropertyProfileIndex = _CmedPropertyProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 3, 1, 2),
    _CmedPropertyProfileIndex_Type()
)
cmedPropertyProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmedPropertyProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmedPropertyProfileIndex.setDescription("This is the index to the PropertyProfile This is just a 'counter' through the cmedPropertyProfile Table. ie, property=1 property=2 etc.")
_CmedPropertyProfileProperty_Type = AutonomousType
_CmedPropertyProfileProperty_Object = MibTableColumn
cmedPropertyProfileProperty = _CmedPropertyProfileProperty_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 3, 1, 3),
    _CmedPropertyProfileProperty_Type()
)
cmedPropertyProfileProperty.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedPropertyProfileProperty.setStatus("current")
if mibBuilder.loadTexts:
    cmedPropertyProfileProperty.setDescription("The Property supported by this Profile. This is an Object ID (OID) defined in a package MIB to identify a Particular property (such as AnalogLines, Tones etc).")
_CmedPropertyProfileRowStatus_Type = RowStatus
_CmedPropertyProfileRowStatus_Object = MibTableColumn
cmedPropertyProfileRowStatus = _CmedPropertyProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 3, 3, 1, 4),
    _CmedPropertyProfileRowStatus_Type()
)
cmedPropertyProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmedPropertyProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmedPropertyProfileRowStatus.setDescription("It is used to create new rows in this table, modify existing rows, and to delete existing rows.")
_CmedProperties_ObjectIdentity = ObjectIdentity
cmedProperties = _CmedProperties_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 1, 4)
)
_CiscoIetfMegacoMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIetfMegacoMIBConformance = _CiscoIetfMegacoMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3)
)
_CmedCompliances_ObjectIdentity = ObjectIdentity
cmedCompliances = _CmedCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 1)
)
_CmedConfigGroups_ObjectIdentity = ObjectIdentity
cmedConfigGroups = _CmedConfigGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 2)
)

# Managed Objects groups

cmedConfig = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 2, 1)
)
cmedConfig.setObjects(
      *(("CISCO-IETF-MEGACO-MIB", "cmedGatewayLinkName"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayIPAddress"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayPort"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayEncodingScheme"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayProtocol"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewaySigTptProtocol"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayAdminStatus"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayOperStatus"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayLastStatusChange"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayResetStatistics"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGatewayRowStatus"))
)
if mibBuilder.loadTexts:
    cmedConfig.setStatus("current")
if mibBuilder.loadTexts:
    cmedConfig.setDescription("This group contains of all the configuration Information for a Media Gateway. This group is mandatory for any implementation managing a media gateway or a group of media gateways")

cmedStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 2, 2)
)
cmedStatsGroup.setObjects(
      *(("CISCO-IETF-MEGACO-MIB", "cmedNumInMessages"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNumInOctets"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNumOutMessages"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNumOutOctets"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNumErrors"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNumTimerRecovery"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTransportNumLosses"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTransportNumSwitchover"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTransportTotalNumAlarms"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTransportLastEvent"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTransportLastEventTime"),
        ("CISCO-IETF-MEGACO-MIB", "cmedLastStatisticsReset"))
)
if mibBuilder.loadTexts:
    cmedStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmedStatsGroup.setDescription("This group contains of all the statistics Information for a Media Gateway. This group is mandatory for any implementation managing a media gateway or a group of media gateways")

cmedGwyControllerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 2, 3)
)
cmedGwyControllerGroup.setObjects(
      *(("CISCO-IETF-MEGACO-MIB", "cmedGwyControllerIPAddress"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGwyControllerPort"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGwyControllerAdminStatus"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGwyControllerOperStatus"))
)
if mibBuilder.loadTexts:
    cmedGwyControllerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmedGwyControllerGroup.setDescription("This group contains of all the configuration Information for a Media Gateway Controller. This group is mandatory for any implementation managing a media gateway controller or a group of media gateway controllers. It is also mandatory for implementations managing media gateway(s)")

cmedNextIdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 2, 4)
)
cmedNextIdGroup.setObjects(
      *(("CISCO-IETF-MEGACO-MIB", "cmedNextTerminationId"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNextLinkId"))
)
if mibBuilder.loadTexts:
    cmedNextIdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmedNextIdGroup.setDescription("Agent provides NextId's to the Manager to assist in selecting and creating new table entries. This group is optional for all the implementations. But when it is not implemented, it is the manager's responsibility to uniquely determine these ids")

cmedTermGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 2, 5)
)
cmedTermGroup.setObjects(
      *(("CISCO-IETF-MEGACO-MIB", "cmedTermName"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTermAdminStatus"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTermOperStatus"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTermInterfaceIdentifier"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTermPropertyProfileId"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTermRowStatus"),
        ("CISCO-IETF-MEGACO-MIB", "cmedPropertyProfileProperty"),
        ("CISCO-IETF-MEGACO-MIB", "cmedPropertyProfileRowStatus"))
)
if mibBuilder.loadTexts:
    cmedTermGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmedTermGroup.setDescription("This group contains of all the configuration Information for a termination. This group is mandatory for any implementation managing termination.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmedCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999, 3, 1, 1)
)
cmedCompliance.setObjects(
      *(("CISCO-IETF-MEGACO-MIB", "cmedConfig"),
        ("CISCO-IETF-MEGACO-MIB", "cmedStatsGroup"),
        ("CISCO-IETF-MEGACO-MIB", "cmedGwyControllerGroup"),
        ("CISCO-IETF-MEGACO-MIB", "cmedNextIdGroup"),
        ("CISCO-IETF-MEGACO-MIB", "cmedTermGroup"))
)
if mibBuilder.loadTexts:
    cmedCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmedCompliance.setDescription("Compliance statement for entities which implement the CISCO-IETF-MEGACO-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-MEGACO-MIB",
    **{"CMediaGatewayId": CMediaGatewayId,
       "CMediaGatewayLinkId": CMediaGatewayLinkId,
       "CMediaGatewayTermId": CMediaGatewayTermId,
       "ciscoIetfMegacoMIB": ciscoIetfMegacoMIB,
       "ciscoIetfMegacoMIBNotifs": ciscoIetfMegacoMIBNotifs,
       "ciscoIetfMegacoMIBObjects": ciscoIetfMegacoMIBObjects,
       "cmedConfiguration": cmedConfiguration,
       "cmedLinkIdTable": cmedLinkIdTable,
       "cmedLinkIdEntry": cmedLinkIdEntry,
       "cmedNextLinkId": cmedNextLinkId,
       "cmedGatewayConfigTable": cmedGatewayConfigTable,
       "cmedGatewayConfigEntry": cmedGatewayConfigEntry,
       "cmedGatewayId": cmedGatewayId,
       "cmedGatewayLinkId": cmedGatewayLinkId,
       "cmedGatewayLinkName": cmedGatewayLinkName,
       "cmedGatewayIPAddress": cmedGatewayIPAddress,
       "cmedGatewayPort": cmedGatewayPort,
       "cmedGatewayEncodingScheme": cmedGatewayEncodingScheme,
       "cmedGatewayProtocol": cmedGatewayProtocol,
       "cmedGatewaySigTptProtocol": cmedGatewaySigTptProtocol,
       "cmedGatewayAdminStatus": cmedGatewayAdminStatus,
       "cmedGatewayOperStatus": cmedGatewayOperStatus,
       "cmedGatewayLastStatusChange": cmedGatewayLastStatusChange,
       "cmedGatewayResetStatistics": cmedGatewayResetStatistics,
       "cmedGatewayRowStatus": cmedGatewayRowStatus,
       "cmedGwyControllerTable": cmedGwyControllerTable,
       "cmedGwyControllerEntry": cmedGwyControllerEntry,
       "cmedGwyControllerId": cmedGwyControllerId,
       "cmedGwyControllerIPAddress": cmedGwyControllerIPAddress,
       "cmedGwyControllerPort": cmedGwyControllerPort,
       "cmedGwyControllerAdminStatus": cmedGwyControllerAdminStatus,
       "cmedGwyControllerOperStatus": cmedGwyControllerOperStatus,
       "cmedStatistics": cmedStatistics,
       "cmedGatewayStatsTable": cmedGatewayStatsTable,
       "cmedGatewayStatsEntry": cmedGatewayStatsEntry,
       "cmedNumInMessages": cmedNumInMessages,
       "cmedNumInOctets": cmedNumInOctets,
       "cmedNumOutMessages": cmedNumOutMessages,
       "cmedNumOutOctets": cmedNumOutOctets,
       "cmedNumErrors": cmedNumErrors,
       "cmedNumTimerRecovery": cmedNumTimerRecovery,
       "cmedTransportNumLosses": cmedTransportNumLosses,
       "cmedTransportNumSwitchover": cmedTransportNumSwitchover,
       "cmedTransportTotalNumAlarms": cmedTransportTotalNumAlarms,
       "cmedTransportLastEvent": cmedTransportLastEvent,
       "cmedTransportLastEventTime": cmedTransportLastEventTime,
       "cmedLastStatisticsReset": cmedLastStatisticsReset,
       "cmedConnections": cmedConnections,
       "cmedTermIdTable": cmedTermIdTable,
       "cmedTermIdEntry": cmedTermIdEntry,
       "cmedNextTerminationId": cmedNextTerminationId,
       "cmedTerminationsTable": cmedTerminationsTable,
       "cmedTerminationsEntry": cmedTerminationsEntry,
       "cmedTermId": cmedTermId,
       "cmedTermName": cmedTermName,
       "cmedTermAdminStatus": cmedTermAdminStatus,
       "cmedTermOperStatus": cmedTermOperStatus,
       "cmedTermInterfaceIdentifier": cmedTermInterfaceIdentifier,
       "cmedTermPropertyProfileId": cmedTermPropertyProfileId,
       "cmedTermRowStatus": cmedTermRowStatus,
       "cmedPropertyProfileTable": cmedPropertyProfileTable,
       "cmedPropertyProfileEntry": cmedPropertyProfileEntry,
       "cmedPropertyProfileId": cmedPropertyProfileId,
       "cmedPropertyProfileIndex": cmedPropertyProfileIndex,
       "cmedPropertyProfileProperty": cmedPropertyProfileProperty,
       "cmedPropertyProfileRowStatus": cmedPropertyProfileRowStatus,
       "cmedProperties": cmedProperties,
       "ciscoIetfMegacoMIBConformance": ciscoIetfMegacoMIBConformance,
       "cmedCompliances": cmedCompliances,
       "cmedCompliance": cmedCompliance,
       "cmedConfigGroups": cmedConfigGroups,
       "cmedConfig": cmedConfig,
       "cmedStatsGroup": cmedStatsGroup,
       "cmedGwyControllerGroup": cmedGwyControllerGroup,
       "cmedNextIdGroup": cmedNextIdGroup,
       "cmedTermGroup": cmedTermGroup}
)
