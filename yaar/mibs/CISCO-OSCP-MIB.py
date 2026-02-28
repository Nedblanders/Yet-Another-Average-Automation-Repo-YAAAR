# SNMP MIB module (CISCO-OSCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OSCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:46 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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

ciscoOscpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202)
)
if mibBuilder.loadTexts:
    ciscoOscpMIB.setRevisions(
        ("2001-05-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoOscpMIB.setLastUpdated("200105180000Z")
if mibBuilder.loadTexts:
    ciscoOscpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOscpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoOscpMIB.setDescription("The MIB module for managing the Cisco Optical Supervisory Channel Protocol (OSCP). The OSCP is used to determine and maintain wavelength connectivity with remote nodes. OSCP includes support for bundles of wavelengths to a common remote node, including dynamic selection of the message channel on one wavelength to carry control and management traffic for the entire wavelength bundle.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CoscpSwitchId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6

    if mibBuilder.loadTexts:
        description = "A switch identifier - this is used to identify the originator and recipient of the OSCP hello packets. A valid switch identifier has a value different than all zeros. A switch identifier value of all zeros indicates that the switch identifier of a remote switch is not yet known."


class CoscpPortId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An OSCP port ID - this is used to identify a point of attachment of an optical wavelength to a given switch. The distinguished value 0 indicates that no port is specified. The terms link and wavelength are used interchangeably. Thus the Optical Supervisory Channel (OSC) is created on a given wavelength (link)."


class CoscpBundleId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "An OSCP bundling identifier - this is used to determine which wavelengths to a given remote switch are to be aggregated and treated as a single logical link with a single control channel. This control channel is called the Optical Supervisory Channel (OSC). The scope of a bundle identifier value is limited to wavelengths between the same pair of switches. The same bundle identifier value may be used for wavelengths between other pairs of nodes without confusion."


class CoscpVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("version1", 2))
    )

    if mibBuilder.loadTexts:
        description = "Indicates a version of OSCP."


# MIB Managed Objects in the order of their OIDs

_CiscoOscpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoOscpMIBObjects = _CiscoOscpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1)
)
_CiscoOscpBaseGroup_ObjectIdentity = ObjectIdentity
ciscoOscpBaseGroup = _CiscoOscpBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1)
)
_CoscpHighestVersion_Type = CoscpVersion
_CoscpHighestVersion_Object = MibScalar
coscpHighestVersion = _CoscpHighestVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 1),
    _CoscpHighestVersion_Type()
)
coscpHighestVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpHighestVersion.setStatus("current")
if mibBuilder.loadTexts:
    coscpHighestVersion.setDescription("The highest version of OSCP that the software in this switch is capable of executing. If the version of a received hello packet is greater than coscpHighestVersion, the received hello packet will be discarded.")
_CoscpLowestVersion_Type = CoscpVersion
_CoscpLowestVersion_Object = MibScalar
coscpLowestVersion = _CoscpLowestVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 2),
    _CoscpLowestVersion_Type()
)
coscpLowestVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLowestVersion.setStatus("current")
if mibBuilder.loadTexts:
    coscpLowestVersion.setDescription("The lowest version of OSCP that the software in this switch is capable of executing. If the version of a received hello packet is smaller than coscpLowestVersion, the received hello packet will be discarded. The switch supports all OSCP versions between the lowest and the highest versions inclusive.")
_CoscpSwitchId_Type = CoscpSwitchId
_CoscpSwitchId_Object = MibScalar
coscpSwitchId = _CoscpSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 3),
    _CoscpSwitchId_Type()
)
coscpSwitchId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    coscpSwitchId.setDescription("The value this switch is using to represent itself as a network node. This should be a globally unique identifier. Typically this value is a MAC address preconfigured in the switch hardware.")


class _CoscpPriorityChangeMode_Type(Integer32):
    """Custom type coscpPriorityChangeMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("immediate", 1),
          ("delayed", 2))
    )


_CoscpPriorityChangeMode_Type.__name__ = "Integer32"
_CoscpPriorityChangeMode_Object = MibScalar
coscpPriorityChangeMode = _CoscpPriorityChangeMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 4),
    _CoscpPriorityChangeMode_Type()
)
coscpPriorityChangeMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpPriorityChangeMode.setStatus("current")
if mibBuilder.loadTexts:
    coscpPriorityChangeMode.setDescription("This value defines how OSCP will react to a change in the configured value of coscpLinkSelPriority. If the value is set to 'immediate', the reevaluation of the selected OSC in the bundle occurs immediately. If the value is set to 'delayed', then the OSC reevaluation can happen only when the current OSC goes out of the 'twoWay' state.")


class _CoscpHelloHoldDown_Type(Unsigned32):
    """Custom type coscpHelloHoldDown based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 10000),
    )


_CoscpHelloHoldDown_Type.__name__ = "Unsigned32"
_CoscpHelloHoldDown_Object = MibScalar
coscpHelloHoldDown = _CoscpHelloHoldDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 5),
    _CoscpHelloHoldDown_Type()
)
coscpHelloHoldDown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpHelloHoldDown.setStatus("current")
if mibBuilder.loadTexts:
    coscpHelloHoldDown.setUnits("milliseconds")
if mibBuilder.loadTexts:
    coscpHelloHoldDown.setDescription("In OSCP, some hello packets are generated periodically while others are triggered by events. Specifically, event-triggered hellos are sent upon every state change (except 'oneWay' to 'twoWay') and when a change occurs in the bundle identifier. To avoid potential system misbehavior in which hello packets would be triggered in an uncontrolled fashion, a hello hold down timer is introduced that prevents successive event-triggered hellos from being sent in too short a time interval. This object contains the minimum time between (triggered) hellos. This value must be smaller than 75% of the value of coscpHelloInterval.")


class _CoscpHelloInterval_Type(Unsigned32):
    """Custom type coscpHelloInterval based on Unsigned32"""
    defaultValue = 3000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(150, 30000),
    )


_CoscpHelloInterval_Type.__name__ = "Unsigned32"
_CoscpHelloInterval_Object = MibScalar
coscpHelloInterval = _CoscpHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 6),
    _CoscpHelloInterval_Type()
)
coscpHelloInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    coscpHelloInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    coscpHelloInterval.setDescription("The average time interval between successive hellos sent by this switch on each link running OSCP, in the absence of triggered hellos.")


class _CoscpHelloInactivityFactor_Type(Unsigned32):
    """Custom type coscpHelloInactivityFactor based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 50),
    )


_CoscpHelloInactivityFactor_Type.__name__ = "Unsigned32"
_CoscpHelloInactivityFactor_Object = MibScalar
coscpHelloInactivityFactor = _CoscpHelloInactivityFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 7),
    _CoscpHelloInactivityFactor_Type()
)
coscpHelloInactivityFactor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpHelloInactivityFactor.setStatus("current")
if mibBuilder.loadTexts:
    coscpHelloInactivityFactor.setDescription("The value for the Hello Inactivity factor that this switch will use to determine when a link has gone down. A link will be returned to the 'attempt' state if the switch has not received an OSCP hello packet for an interval of time equal to coscpHelloInactivityFactor multiplied by the remote switch's advertised Hello Interval from the most recent received hello packet.")


class _CoscpNotifiesEnabled_Type(TruthValue):
    """Custom type coscpNotifiesEnabled based on TruthValue"""
    defaultValue = 2


_CoscpNotifiesEnabled_Type.__name__ = "TruthValue"
_CoscpNotifiesEnabled_Object = MibScalar
coscpNotifiesEnabled = _CoscpNotifiesEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 1, 8),
    _CoscpNotifiesEnabled_Type()
)
coscpNotifiesEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpNotifiesEnabled.setStatus("current")
if mibBuilder.loadTexts:
    coscpNotifiesEnabled.setDescription("Notifications that OSCP has gone down on a link are enabled if this value is set to 'true'.")
_CoscpLinkTable_Object = MibTable
coscpLinkTable = _CoscpLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2)
)
if mibBuilder.loadTexts:
    coscpLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkTable.setDescription("This table contains the objects necessary to describe the operation of OSCP over wavelengths that terminate at this switch. There is one entry for each wavelength that has a message channel for control and management purposes. The table is also used to configure the parameters used to control aggregation of multiple wavelengths that terminate at the same remote switch. Most of the information in this table is discovered by OSCP dynamically.")
_CoscpLinkEntry_Object = MibTableRow
coscpLinkEntry = _CoscpLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1)
)
coscpLinkEntry.setIndexNames(
    (0, "CISCO-OSCP-MIB", "coscpLinkPortId"),
)
if mibBuilder.loadTexts:
    coscpLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkEntry.setDescription("An entry in the table, containing information about a link attached to a switch running OSCP.")
_CoscpLinkPortId_Type = CoscpPortId
_CoscpLinkPortId_Object = MibTableColumn
coscpLinkPortId = _CoscpLinkPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 1),
    _CoscpLinkPortId_Type()
)
coscpLinkPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coscpLinkPortId.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkPortId.setDescription("The Port Identifier of the link as selected by the local switch. This value has meaning only within the context of the switch to which the port is attached. This value is invariant across system restarts.")


class _CoscpLinkType_Type(Integer32):
    """Custom type coscpLinkType based on Integer32"""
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
          ("dedicatedWavelength", 2),
          ("inBand", 3))
    )


_CoscpLinkType_Type.__name__ = "Integer32"
_CoscpLinkType_Object = MibTableColumn
coscpLinkType = _CoscpLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 2),
    _CoscpLinkType_Type()
)
coscpLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkType.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkType.setDescription("This object indicates the type of link being described. A link type of 'dedicatedWavelength' represents a wavelength that is dedicated to carrying control and network management traffic, rather than user data. A dedicated wavelength should be terminated on the switch that physically connects to the fiber carrying that wavelength, i.e., the remote switch should be a physical neighbor. A link type of 'inBand' represents a message channel used to carry control and management traffic on a wavelength that otherwise carries user data. An 'inBand' link does not need to be terminated on the switch that physically connects to the fiber carrying that wavelength, i.e., the remote switch need not be a physical neighbor.")
_CoscpLinkVersion_Type = CoscpVersion
_CoscpLinkVersion_Object = MibTableColumn
coscpLinkVersion = _CoscpLinkVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 3),
    _CoscpLinkVersion_Type()
)
coscpLinkVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkVersion.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkVersion.setDescription("This object indicates the version of OSCP used to exchange information over this link. If communication with the remote switch has not yet been established, then the Version is set to 'unknown'.")


class _CoscpLinkHelloState_Type(Integer32):
    """Custom type coscpLinkHelloState based on Integer32"""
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
        *(("down", 1),
          ("attempt", 2),
          ("oneWay", 3),
          ("twoWay", 4))
    )


_CoscpLinkHelloState_Type.__name__ = "Integer32"
_CoscpLinkHelloState_Object = MibTableColumn
coscpLinkHelloState = _CoscpLinkHelloState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 4),
    _CoscpLinkHelloState_Type()
)
coscpLinkHelloState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkHelloState.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkHelloState.setDescription("This object indicates the state of the Hello protocol exchange over this link. The 'down' state is the initial state of the OSCP Hello finite state machine. This state is also reached when lower-level protocols declare that the wavelength is not usable. No hello packets are sent or received in this state. The 'attempt' state indicates that either no hellos or hellos with mismatch information have recently been received from the remote switch. In this state, attempts are made to contact the remote switch by periodically sending hellos with period coscpHelloInterval. The 'oneWay' state indicates that Hellos have recently been received from the remote switch, but the remote switch identifier and the remote port identifier in the remote switch's hello packets were set to zero. This means that the remote switch does not know the identity of this switch. The 'twoWay' state indicates that hellos have recently been received from the remote switch including the correct remote switch identifier and remote port identifier fields. This means that bi-directional communication with the remote switch over the message channel on this wavelength has been achieved. The link is now capable of becoming the active OSC for a wavelength bundle. A link that is not in the 'twoWay' state is not capable of becoming the active OSC for a wavelength bundle.")
_CoscpLinkRemoteSwitchId_Type = CoscpSwitchId
_CoscpLinkRemoteSwitchId_Object = MibTableColumn
coscpLinkRemoteSwitchId = _CoscpLinkRemoteSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 5),
    _CoscpLinkRemoteSwitchId_Type()
)
coscpLinkRemoteSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkRemoteSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkRemoteSwitchId.setDescription("This object indicates the switch identifier of the remote switch on the other end of the link.")
_CoscpLinkRemotePortId_Type = CoscpPortId
_CoscpLinkRemotePortId_Object = MibTableColumn
coscpLinkRemotePortId = _CoscpLinkRemotePortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 6),
    _CoscpLinkRemotePortId_Type()
)
coscpLinkRemotePortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkRemotePortId.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkRemotePortId.setDescription("This object indicates the port identifier of the port at the remote end of the link as assigned by the remote switch.")
_CoscpLinkDerivedBundleId_Type = CoscpBundleId
_CoscpLinkDerivedBundleId_Object = MibTableColumn
coscpLinkDerivedBundleId = _CoscpLinkDerivedBundleId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 7),
    _CoscpLinkDerivedBundleId_Type()
)
coscpLinkDerivedBundleId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkDerivedBundleId.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkDerivedBundleId.setDescription("This object identifies the wavelength bundle to the remote switch that this link belongs to. All links with the same value of coscpLinkRemoteSwitchId and the same value of this object are aggregated and treated as a single logical link with a single control channel. The aggregated logical link that contains this link is shown in coscpBundleTable as the coscpBundleEntry with coscpBundleRemoteSwitchId value equal to the value of coscpLinkRemoteSwitchId and with coscpBundleId value equal to the value of this object. The value of this object is derived from the bundle identifier advertised by this switch in the OSCP (specified in coscpLinkConfigBundleId) and the bundle identifier advertised by the remote switch. The two switches on either end of the link run the same algorithm on the same information to determine common values of the derived bundle identifier. The derivation process is intended for minimal configuration as well as acceptable behavior in the face of misconfiguration. By default all links have the coscpLinkConfigBundleId value zero. Since all links have the same default value, the default behavior is to aggregate all links between two switches into a single logical link with derived bundle identifier value zero. In order to assign a non-default bundle identifier to a link between two switches, only one side needs to be configured with the non-default value. The coscpLinkConfigBundleId value zero indicates that the switch will use as the derived bundle identifier value whatever value the remote switch has. The algorithm for computing the value of the derived bundle identifier is: 1. If the two switches exchange identical values of the configured bundle identifier, that value becomes the derived bundle identifier. 2. If the configured bundle identifier value of one of the switches is zero and that of the other switch is non-zero, the non-zero value becomes the derived bundle identifier value. 3. If the configured bundle identifier values of the two switches are different and both non-zero, the link has been misconfigured and the derived bundle identifier value becomes zero.")


class _CoscpLinkConfigBundleId_Type(CoscpBundleId):
    """Custom type coscpLinkConfigBundleId based on CoscpBundleId"""
    defaultValue = 0


_CoscpLinkConfigBundleId_Type.__name__ = "CoscpBundleId"
_CoscpLinkConfigBundleId_Object = MibTableColumn
coscpLinkConfigBundleId = _CoscpLinkConfigBundleId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 8),
    _CoscpLinkConfigBundleId_Type()
)
coscpLinkConfigBundleId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpLinkConfigBundleId.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkConfigBundleId.setDescription("This object specifies the identifier of the wavelength bundle to the remote switch configured for this link. The configured bundle identifier is carried in the OSCP hello packet. At both this switch and the remote switch, the configured bundle identifier is used to derive coscpLinkDerivedBundleId according to the algorithm presented in the description of the coscpLinkDerivedBundleId. By default all links have the value zero. Since all links have the same default value, the default behavior is to aggregate all links between two switches into a single logical link with derived bundle identifier value zero. In order to assign a non-default bundle identifier to a link between two switches, only one side needs to be configured with the non-default value. The distinguished value zero indicates that the switch will use as the derived bundle identifier value whatever value the remote switch has.")
_CoscpLinkIfIndex_Type = InterfaceIndex
_CoscpLinkIfIndex_Object = MibTableColumn
coscpLinkIfIndex = _CoscpLinkIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 9),
    _CoscpLinkIfIndex_Type()
)
coscpLinkIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkIfIndex.setDescription("The interface index identifying this link.")


class _CoscpLinkSelPriority_Type(Unsigned32):
    """Custom type coscpLinkSelPriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CoscpLinkSelPriority_Type.__name__ = "Unsigned32"
_CoscpLinkSelPriority_Object = MibTableColumn
coscpLinkSelPriority = _CoscpLinkSelPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 10),
    _CoscpLinkSelPriority_Type()
)
coscpLinkSelPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    coscpLinkSelPriority.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkSelPriority.setDescription("This object indicates the priority with which this link gets selected as the active Optical Supervisory Channel (OSC) when multiple links are present in the same wavelength bundle. If selected, this link will be used to transmit all control and network management traffic to the remote switch, for the entire wavelength bundle. The link with the highest value of the selection priority is chosen by this switch to be the active OSC. Only links in the wavelength bundle that have coscpLinkHelloState value 'twoWay' are considered. If there is more than one link with the same highest value of the selection priority, the choice between these links is arbitrary. If it is desired to have one OSC link candidate be picked over another, its priority should be configured to a higher value than other candidate links. The OSCP will react to a reconfiguration of the selection priority according to the rules defined for the configured variable coscpPriorityChangeMode.")
_CoscpLinkInHellos_Type = Counter32
_CoscpLinkInHellos_Object = MibTableColumn
coscpLinkInHellos = _CoscpLinkInHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 11),
    _CoscpLinkInHellos_Type()
)
coscpLinkInHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkInHellos.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkInHellos.setDescription("This object contains a count of the number of Hello packets received over this link.")
_CoscpLinkInDiscardedHellos_Type = Counter32
_CoscpLinkInDiscardedHellos_Object = MibTableColumn
coscpLinkInDiscardedHellos = _CoscpLinkInDiscardedHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 12),
    _CoscpLinkInDiscardedHellos_Type()
)
coscpLinkInDiscardedHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkInDiscardedHellos.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkInDiscardedHellos.setDescription("This object contains a count of the number of Hello packets received over this link that were discarded since the version of the received Hello packet was outside the range of coscpLowestVersion to coscpHighestVersion.")
_CoscpLinkOutHellos_Type = Counter32
_CoscpLinkOutHellos_Object = MibTableColumn
coscpLinkOutHellos = _CoscpLinkOutHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 13),
    _CoscpLinkOutHellos_Type()
)
coscpLinkOutHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkOutHellos.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkOutHellos.setDescription("This object contains a count of the number of Hello packets transmitted over this link.")
_CoscpLinkTransDown_Type = Counter32
_CoscpLinkTransDown_Object = MibTableColumn
coscpLinkTransDown = _CoscpLinkTransDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 2, 1, 14),
    _CoscpLinkTransDown_Type()
)
coscpLinkTransDown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpLinkTransDown.setStatus("current")
if mibBuilder.loadTexts:
    coscpLinkTransDown.setDescription("This object contains a count of the number of times this link transitioned from the 'twoWay' state to a hello state other than 'twoWay'.")
_CoscpBundleTable_Object = MibTable
coscpBundleTable = _CoscpBundleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3)
)
if mibBuilder.loadTexts:
    coscpBundleTable.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleTable.setDescription("This table contains objects describing the wavelength bundles on this switch.")
_CoscpBundleEntry_Object = MibTableRow
coscpBundleEntry = _CoscpBundleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1)
)
coscpBundleEntry.setIndexNames(
    (0, "CISCO-OSCP-MIB", "coscpBundleRemoteSwitchId"),
    (0, "CISCO-OSCP-MIB", "coscpBundleId"),
)
if mibBuilder.loadTexts:
    coscpBundleEntry.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleEntry.setDescription("Each entry contains information about one wavelength bundle to one remote switch. The wavelength bundle is modeled as a single logical link (identified by coscpBundleIfIndex) with a single control and management channel. This logical link is known as the Optical Supervisory Channel (OSC). At any one time, only one wavelength in the bundle is selected to transmit the OSC control and network management traffic. This link is identified by coscpBundleActivePortId. The wavelength bundle must be created by a manager using the coscpBundleRowStatus object. Once the row has been activated, an interface index is assigned by the agent and shown in coscpBundleIfIndex. This value can then be used by the manager to configure control and management protocols, e.g. to configure the OSC's IP address. Aside from coscpBundleRowStatus, the other objects in the row are read-only, since they reflect the dynamic state of the wavelength bundle as determined by OSCP. The wavelength bundle does not become operational until at least one component link reaches the hello state 'twoWay', i.e., until at least one entry in coscpLinkTable with coscpLinkRemoteSwitchId value equal to the value of coscpBundleRemoteSwitchId and coscpLinkDerivedBundleId value equal to the value of coscpBundleId has coscpLinkHelloState value 'twoWay'. The operational status of the wavelength bundle is indicated by the value of ifOperStatus in the ifEntry with ifIndex value equal to the value of coscpBundleIfIndex.")
_CoscpBundleRemoteSwitchId_Type = CoscpSwitchId
_CoscpBundleRemoteSwitchId_Object = MibTableColumn
coscpBundleRemoteSwitchId = _CoscpBundleRemoteSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1, 1),
    _CoscpBundleRemoteSwitchId_Type()
)
coscpBundleRemoteSwitchId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coscpBundleRemoteSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleRemoteSwitchId.setDescription("The switch identifier of the remote switch.")
_CoscpBundleId_Type = CoscpBundleId
_CoscpBundleId_Object = MibTableColumn
coscpBundleId = _CoscpBundleId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1, 2),
    _CoscpBundleId_Type()
)
coscpBundleId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coscpBundleId.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleId.setDescription("The bundle identifier value used to distinguish this wavelength bundle from other wavelength bundles to the same remote switch. All entries in coscpLinkTable with the value of coscpLinkRemoteSwitchId equal to the value of coscpBundleRemoteSwitchId and with the value of coscpLinkDerivedBundleId equal to the value of this object identify links that are present in this wavelength bundle.")
_CoscpBundleActivePortId_Type = CoscpPortId
_CoscpBundleActivePortId_Object = MibTableColumn
coscpBundleActivePortId = _CoscpBundleActivePortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1, 3),
    _CoscpBundleActivePortId_Type()
)
coscpBundleActivePortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpBundleActivePortId.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleActivePortId.setDescription("The port identifier of the link currently selected as the active OSC. This link is used to transmit all OSC control and network management traffic to the remote switch, for the entire wavelength bundle.")
_CoscpBundleIfIndex_Type = InterfaceIndex
_CoscpBundleIfIndex_Object = MibTableColumn
coscpBundleIfIndex = _CoscpBundleIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1, 4),
    _CoscpBundleIfIndex_Type()
)
coscpBundleIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpBundleIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleIfIndex.setDescription("The interface index assigned by the agent to represent the OSC for the wavelength bundle.")
_CoscpBundlePortCount_Type = Gauge32
_CoscpBundlePortCount_Object = MibTableColumn
coscpBundlePortCount = _CoscpBundlePortCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1, 5),
    _CoscpBundlePortCount_Type()
)
coscpBundlePortCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coscpBundlePortCount.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundlePortCount.setDescription("A count of the total number of component links in the wavelength bundle that have coscpLinkHelloState value 'twoWay'.")
_CoscpBundleRowStatus_Type = RowStatus
_CoscpBundleRowStatus_Object = MibTableColumn
coscpBundleRowStatus = _CoscpBundleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 1, 3, 1, 6),
    _CoscpBundleRowStatus_Type()
)
coscpBundleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coscpBundleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    coscpBundleRowStatus.setDescription("This object is used to create a new row or to modify or delete an existing row in this table. Each row in the table must be created using this object. Once the row has been activated, an interface index is assigned by the agent and shown in coscpBundleIfIndex. This value can then be used by the manager to configure control and management protocols, e.g. to configure the OSC's IP address. After the row has been activated, this object cannot be set to any value other than 'destroy'. The row status never changes to 'notInService' after reaching the value 'active'.")
_CiscoOscpMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoOscpMIBNotifications = _CiscoOscpMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 2)
)
_CiscoOscpNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoOscpNotificationsPrefix = _CiscoOscpNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 2, 0)
)
_CiscoOscpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoOscpMIBConformance = _CiscoOscpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3)
)
_CiscoOscpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoOscpMIBCompliances = _CiscoOscpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3, 1)
)
_CiscoOscpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoOscpMIBGroups = _CiscoOscpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3, 2)
)

# Managed Objects groups

ciscoOscpBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3, 2, 1)
)
ciscoOscpBasicGroup.setObjects(
      *(("CISCO-OSCP-MIB", "coscpHighestVersion"),
        ("CISCO-OSCP-MIB", "coscpLowestVersion"),
        ("CISCO-OSCP-MIB", "coscpSwitchId"),
        ("CISCO-OSCP-MIB", "coscpHelloHoldDown"),
        ("CISCO-OSCP-MIB", "coscpHelloInterval"),
        ("CISCO-OSCP-MIB", "coscpHelloInactivityFactor"),
        ("CISCO-OSCP-MIB", "coscpNotifiesEnabled"),
        ("CISCO-OSCP-MIB", "coscpLinkType"),
        ("CISCO-OSCP-MIB", "coscpLinkVersion"),
        ("CISCO-OSCP-MIB", "coscpLinkHelloState"),
        ("CISCO-OSCP-MIB", "coscpLinkRemoteSwitchId"),
        ("CISCO-OSCP-MIB", "coscpLinkRemotePortId"),
        ("CISCO-OSCP-MIB", "coscpLinkIfIndex"),
        ("CISCO-OSCP-MIB", "coscpLinkInHellos"),
        ("CISCO-OSCP-MIB", "coscpLinkInDiscardedHellos"),
        ("CISCO-OSCP-MIB", "coscpLinkOutHellos"),
        ("CISCO-OSCP-MIB", "coscpLinkTransDown"))
)
if mibBuilder.loadTexts:
    ciscoOscpBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoOscpBasicGroup.setDescription("A collection of cisco specific MIB objects used for management of OSCP.")

ciscoOscpBundleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3, 2, 2)
)
ciscoOscpBundleGroup.setObjects(
      *(("CISCO-OSCP-MIB", "coscpPriorityChangeMode"),
        ("CISCO-OSCP-MIB", "coscpLinkDerivedBundleId"),
        ("CISCO-OSCP-MIB", "coscpLinkConfigBundleId"),
        ("CISCO-OSCP-MIB", "coscpLinkSelPriority"),
        ("CISCO-OSCP-MIB", "coscpBundleActivePortId"),
        ("CISCO-OSCP-MIB", "coscpBundleIfIndex"),
        ("CISCO-OSCP-MIB", "coscpBundlePortCount"),
        ("CISCO-OSCP-MIB", "coscpBundleRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoOscpBundleGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoOscpBundleGroup.setDescription("A collection of cisco specific MIB objects used for management of wavelength bundles to a common remote node that are controlled by OSCP.")


# Notification objects

coscpNotifyTransDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 2, 0, 1)
)
coscpNotifyTransDown.setObjects(
    ("CISCO-OSCP-MIB", "coscpLinkTransDown")
)
if mibBuilder.loadTexts:
    coscpNotifyTransDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coscpNotifyTransDown.setDescription("A coscpNotifyTransDown notification is sent when the value of an instance of coscpTransDown increments. This indicates that a link exited the 'twoWay' state and cannot be used to carry control and management traffic for an optical supervisory channel.")


# Notifications groups

ciscoOscpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3, 2, 3)
)
ciscoOscpNotificationsGroup.setObjects(
    ("CISCO-OSCP-MIB", "coscpNotifyTransDown")
)
if mibBuilder.loadTexts:
    ciscoOscpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOscpNotificationsGroup.setDescription("A collection of cisco specific notifications used for management of OSCP.")


# Agent capabilities


# Module compliance

ciscoOscpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 202, 3, 1, 1)
)
ciscoOscpMIBCompliance.setObjects(
      *(("CISCO-OSCP-MIB", "ciscoOscpBasicGroup"),
        ("CISCO-OSCP-MIB", "ciscoOscpNotificationsGroup"),
        ("CISCO-OSCP-MIB", "ciscoOscpBundleGroup"))
)
if mibBuilder.loadTexts:
    ciscoOscpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOscpMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco OSCP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OSCP-MIB",
    **{"CoscpSwitchId": CoscpSwitchId,
       "CoscpPortId": CoscpPortId,
       "CoscpBundleId": CoscpBundleId,
       "CoscpVersion": CoscpVersion,
       "ciscoOscpMIB": ciscoOscpMIB,
       "ciscoOscpMIBObjects": ciscoOscpMIBObjects,
       "ciscoOscpBaseGroup": ciscoOscpBaseGroup,
       "coscpHighestVersion": coscpHighestVersion,
       "coscpLowestVersion": coscpLowestVersion,
       "coscpSwitchId": coscpSwitchId,
       "coscpPriorityChangeMode": coscpPriorityChangeMode,
       "coscpHelloHoldDown": coscpHelloHoldDown,
       "coscpHelloInterval": coscpHelloInterval,
       "coscpHelloInactivityFactor": coscpHelloInactivityFactor,
       "coscpNotifiesEnabled": coscpNotifiesEnabled,
       "coscpLinkTable": coscpLinkTable,
       "coscpLinkEntry": coscpLinkEntry,
       "coscpLinkPortId": coscpLinkPortId,
       "coscpLinkType": coscpLinkType,
       "coscpLinkVersion": coscpLinkVersion,
       "coscpLinkHelloState": coscpLinkHelloState,
       "coscpLinkRemoteSwitchId": coscpLinkRemoteSwitchId,
       "coscpLinkRemotePortId": coscpLinkRemotePortId,
       "coscpLinkDerivedBundleId": coscpLinkDerivedBundleId,
       "coscpLinkConfigBundleId": coscpLinkConfigBundleId,
       "coscpLinkIfIndex": coscpLinkIfIndex,
       "coscpLinkSelPriority": coscpLinkSelPriority,
       "coscpLinkInHellos": coscpLinkInHellos,
       "coscpLinkInDiscardedHellos": coscpLinkInDiscardedHellos,
       "coscpLinkOutHellos": coscpLinkOutHellos,
       "coscpLinkTransDown": coscpLinkTransDown,
       "coscpBundleTable": coscpBundleTable,
       "coscpBundleEntry": coscpBundleEntry,
       "coscpBundleRemoteSwitchId": coscpBundleRemoteSwitchId,
       "coscpBundleId": coscpBundleId,
       "coscpBundleActivePortId": coscpBundleActivePortId,
       "coscpBundleIfIndex": coscpBundleIfIndex,
       "coscpBundlePortCount": coscpBundlePortCount,
       "coscpBundleRowStatus": coscpBundleRowStatus,
       "ciscoOscpMIBNotifications": ciscoOscpMIBNotifications,
       "ciscoOscpNotificationsPrefix": ciscoOscpNotificationsPrefix,
       "coscpNotifyTransDown": coscpNotifyTransDown,
       "ciscoOscpMIBConformance": ciscoOscpMIBConformance,
       "ciscoOscpMIBCompliances": ciscoOscpMIBCompliances,
       "ciscoOscpMIBCompliance": ciscoOscpMIBCompliance,
       "ciscoOscpMIBGroups": ciscoOscpMIBGroups,
       "ciscoOscpBasicGroup": ciscoOscpBasicGroup,
       "ciscoOscpBundleGroup": ciscoOscpBundleGroup,
       "ciscoOscpNotificationsGroup": ciscoOscpNotificationsGroup}
)
