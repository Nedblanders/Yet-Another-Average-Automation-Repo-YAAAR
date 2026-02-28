# SNMP MIB module (CISCO-APS-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-APS-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:42 2026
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

(CApsK1K2,
 cApsChanConfigEntry,
 cApsChanStatusEntry,
 cApsConfigEntry,
 cApsStatusEntry) = mibBuilder.importSymbols(
    "CISCO-APS-MIB",
    "CApsK1K2",
    "cApsChanConfigEntry",
    "cApsChanStatusEntry",
    "cApsConfigEntry",
    "cApsStatusEntry")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

cApsExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 72)
)
if mibBuilder.loadTexts:
    cApsExtMIB.setRevisions(
        ("2003-01-31 00:00",
         "2002-05-31 00:00",
         "2002-05-20 00:00",
         "2001-05-21 00:00")
    )
if mibBuilder.loadTexts:
    cApsExtMIB.setLastUpdated("200301310000Z")
if mibBuilder.loadTexts:
    cApsExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cApsExtMIB.setContactInfo("Cisco Systems, Inc. Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS Email: optmgmt-dev@cisco.com")
if mibBuilder.loadTexts:
    cApsExtMIB.setDescription("The Cisco APS Extension MIB extends the Cisco APS MIB in order to a) support path APS architectures and b) support interfaces other than SONET (e.g. Cisco CDL). For configuration and monitoring of APS for CDL interfaces, all objects and notifications in the Cisco APS MIB apply, with the exception of the following: - cApsStatusK1K2Rcv and cApsStatusK1K2Trans in cApsStatusEntry, - cApsConfigSdBerThreshold and cApsConfigSfBerThreshold in cApsConfigEntry, - cApsChanStatusSignalDegrades and cApsChanStatusSignalFailures in cApsChanStatusEntry, - cApsStatusFEPLFs in cApsStatusEntry, - cApsEventFEPLF. Whenever the description of an object in the Cisco APS MIB refers to a SONET LTE interface, this applies to CDL terminating interfaces as well. CDL interfaces have ifType values other than 'sonet'. For SONET path APS support, whenever the description of an object in the Cisco APS MIB refers to a SONET LTE interface, this applies to SONET PTE interfaces as well. SONET PTE interfaces have ifType values 'sonetPath'. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CdlApsBytes(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2

    if mibBuilder.loadTexts:
        description = "This Textual Convention describes an object that stores the APS protocol field used in CDL. The semantics of the CDL APS protocol field are similar to those of the SONET K1 and K2 byte APS protocol field. "


class CApsMessageTransport(TextualConvention, Integer32):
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
        *(("none", 1),
          ("autoSelect", 2),
          ("dcc", 3),
          ("apsChannel", 4),
          ("ip", 5),
          ("osc", 6))
    )

    if mibBuilder.loadTexts:
        description = "The type of transport used to exchange APS protocol messages. none There is no APS message exchange between the endpoints of the associated channels. autoSelect APS automatically selects a transport mechanism to send APS messages. The following transport mechanisms are attempted, in the following order of priority: - apsChannel - dcc - osc dcc APS messages are transmitted over the data communications channels (DCCs) in the overhead of the associated channels. apsChannel APS messages are transmitted in overhead bytes of the associated channels that are defined specifically to carry APS messages. ip APS messages are transmitted over IP. The IP network can consist of any combination of data communication channels (DCCs), optical supervisory channels (OSCs), and out-of-band Data Communication Networks (DCNs). osc APS messages are transmitted over the Optical Supervisory Channel (OSC). "


class CApsChannelConfigNumber(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 14),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention describes an object that is set to a unique channel number within an APS group. The value 0 indicates the null channel. The values 1-14 define a working channel. "
    if mibBuilder.loadTexts:
        reference = "Bellcore (Telcordia Technologies) GR-253-CORE, Issue 2,Revision 2 (January 1999), 5.3.2. "


# MIB Managed Objects in the order of their OIDs

_CApsExtMIBObjects_ObjectIdentity = ObjectIdentity
cApsExtMIBObjects = _CApsExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1)
)
_CApsNotifiesEnable_Type = TruthValue
_CApsNotifiesEnable_Object = MibScalar
cApsNotifiesEnable = _CApsNotifiesEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 1),
    _CApsNotifiesEnable_Type()
)
cApsNotifiesEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cApsNotifiesEnable.setStatus("current")
if mibBuilder.loadTexts:
    cApsNotifiesEnable.setDescription("When this object is set to 'true', it allows the generation of the APS-related notifications defined in the CISCO-APS-MIB. When this object is set to 'false', it prevents the generation of the APS-related notifications defined in the CISCO-APS-MIB. By default, this object is set to 'false'.")
_CApsConfigExtTable_Object = MibTable
cApsConfigExtTable = _CApsConfigExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2)
)
if mibBuilder.loadTexts:
    cApsConfigExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigExtTable.setDescription("This table augments the cApsConfigTable.")
_CApsConfigExtEntry_Object = MibTableRow
cApsConfigExtEntry = _CApsConfigExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cApsConfigExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigExtEntry.setDescription("A conceptual row in the cApsConfigExtTable.")


class _CApsConfigSpan_Type(Integer32):
    """Custom type cApsConfigSpan based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("hopByHop", 1),
          ("endToEnd", 2))
    )


_CApsConfigSpan_Type.__name__ = "Integer32"
_CApsConfigSpan_Object = MibTableColumn
cApsConfigSpan = _CApsConfigSpan_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 1),
    _CApsConfigSpan_Type()
)
cApsConfigSpan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigSpan.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigSpan.setDescription("The span (hopByHop or endToEnd) for the APS group. hopByHop This refers to linear APS, e.g. linear SONET APS, or hopByHop CDL APS. In a DWDM system, an APS channel may be associated with either an individual wavelength or an optical fiber. All APS channels within an APS group must be of the same type. Systems that support linear APS on an individual wavelength basis, must assign an ifIndex to each such wavelength. endToEnd This refers to path APS, e.g. endToEnd CDL APS. In this configuration, each APS channel in the APS group is associated with an endToEnd user path. This codepoint does not apply to interfaces with an ifType value of 'sonet'. This object may not be modified if the associated cApsConfigRowStatus object is equal to 'active'. ")


class _CApsConfigYcable_Type(Integer32):
    """Custom type cApsConfigYcable based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noYcable", 1),
          ("ycable", 2),
          ("ycableXconnectCommon", 3))
    )


_CApsConfigYcable_Type.__name__ = "Integer32"
_CApsConfigYcable_Object = MibTableColumn
cApsConfigYcable = _CApsConfigYcable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 2),
    _CApsConfigYcable_Type()
)
cApsConfigYcable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigYcable.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigYcable.setDescription("The Y-cable configuration for the APS group associated with user channels. noYcable The APS channels in the APS group are not connected to an external Y-cable. ycable Two user-side interfaces (not necessarily SONET or CDL) are connected to an external y-cable and are grouped into an APS group for endToEnd APS. The received user signal is split in the y-cable coupler and is received on both the interfaces. However, only one interface must transmit toward the user at any given time. With cApsConfigYcable set to 'ycable', the cApsConfigSpan must be set to 'endToEnd'. There must be only two APS channels in an APS group with cApsConfigYcable set to 'ycable'. ycableXconnectCommon This refers to a configuration where two user-side interfaces are connected to an external y-cable. The two signals received on these interface are connected to the same cross connect in the switch. The switch fabric selects one of the two received signals, duplicates it, and forwards it to two network side interfaces grouped for 1+1 linear APS. The received signal from the network side is transmitted to only one user-side interface. cApsConfigSpan is ignored if cApsConfigYcable is set to 'ycableXconnectCommon'. There must be only two APS channels in an APS group with cApsConfigYcable set to 'ycableXconnectCommon'. This object may not be modified if the associated cApsConfigRowStatus object is equal to 'active'. If this object is set to 'ycable' or 'ycableXconnectCommon', the user must shut one of the two channels before setting cApsConfigRowStatus to 'notInService'. ")


class _CApsConfigMinSearchUpInterval_Type(Integer32):
    """Custom type cApsConfigMinSearchUpInterval based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CApsConfigMinSearchUpInterval_Type.__name__ = "Integer32"
_CApsConfigMinSearchUpInterval_Object = MibTableColumn
cApsConfigMinSearchUpInterval = _CApsConfigMinSearchUpInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 3),
    _CApsConfigMinSearchUpInterval_Type()
)
cApsConfigMinSearchUpInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigMinSearchUpInterval.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMinSearchUpInterval.setDescription("This object is instantiated only when the standby interface is not monitored. If both interfaces go down and the standby interface is not monitored, successive switchovers may be used in order to search for an interface that is up. This object specifies the minimum time interval between switchovers when both interfaces go down. A backoff algorithm should be used to increase the time interval between successive switchovers. ")


class _CApsConfigMaxSearchUpInterval_Type(Integer32):
    """Custom type cApsConfigMaxSearchUpInterval based on Integer32"""
    defaultValue = 32

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CApsConfigMaxSearchUpInterval_Type.__name__ = "Integer32"
_CApsConfigMaxSearchUpInterval_Object = MibTableColumn
cApsConfigMaxSearchUpInterval = _CApsConfigMaxSearchUpInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 4),
    _CApsConfigMaxSearchUpInterval_Type()
)
cApsConfigMaxSearchUpInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigMaxSearchUpInterval.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMaxSearchUpInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cApsConfigMaxSearchUpInterval.setDescription("This object is instantiated only when the standby interface is not monitored. If both interfaces go down and the standby interface is not monitored, successive switchovers may be used in order to search for an interface that is up. This object specifies the maximum time interval between switchovers when both interfaces go down. ")


class _CApsConfigSwitchoverEnableInterval_Type(Integer32):
    """Custom type cApsConfigSwitchoverEnableInterval based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CApsConfigSwitchoverEnableInterval_Type.__name__ = "Integer32"
_CApsConfigSwitchoverEnableInterval_Object = MibTableColumn
cApsConfigSwitchoverEnableInterval = _CApsConfigSwitchoverEnableInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 5),
    _CApsConfigSwitchoverEnableInterval_Type()
)
cApsConfigSwitchoverEnableInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigSwitchoverEnableInterval.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigSwitchoverEnableInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cApsConfigSwitchoverEnableInterval.setDescription("This object specifies the value of the timer to control the minimum interval between switchovers. After a switchover, APS is re-enabled only after this amount of time has elapsed, in order to prevent quick successive switchovers. ")


class _CApsConfigMessageTransport_Type(CApsMessageTransport):
    """Custom type cApsConfigMessageTransport based on CApsMessageTransport"""
    defaultValue = 2


_CApsConfigMessageTransport_Type.__name__ = "CApsMessageTransport"
_CApsConfigMessageTransport_Object = MibTableColumn
cApsConfigMessageTransport = _CApsConfigMessageTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 6),
    _CApsConfigMessageTransport_Type()
)
cApsConfigMessageTransport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigMessageTransport.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMessageTransport.setDescription("This object specifies the type of transport configured for exchange of APS protocol messages. The type of transport currently being used is indicated in the cApsStatusMessageTransport object. When this object is set to 'ip', values must be specified for the cApsConfigFarEndIpAddressType, cApsConfigFarEndIpAddress and cApsConfigFarEndGroupName objects. ")


class _CApsConfigMessageHolddown_Type(Integer32):
    """Custom type cApsConfigMessageHolddown based on Integer32"""
    defaultValue = 5000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 10000),
    )


_CApsConfigMessageHolddown_Type.__name__ = "Integer32"
_CApsConfigMessageHolddown_Object = MibTableColumn
cApsConfigMessageHolddown = _CApsConfigMessageHolddown_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 7),
    _CApsConfigMessageHolddown_Type()
)
cApsConfigMessageHolddown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigMessageHolddown.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMessageHolddown.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cApsConfigMessageHolddown.setDescription("The value specified in this object applies when the value of cApsStatusMessageTransport is 'dcc', 'ip', or 'osc'. APS messages are exchanged between systems to support bidirectional or linear operation. To avoid potential system misbehavior in which APS messages would be triggered in an uncontrolled fashion, a hold down timer is introduced that prevents successive event-triggered APS messages from being sent in too short a time interval. This object specifies the minimum time between event driven requests. ")


class _CApsConfigMessageHolddownCount_Type(Integer32):
    """Custom type cApsConfigMessageHolddownCount based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 10),
    )


_CApsConfigMessageHolddownCount_Type.__name__ = "Integer32"
_CApsConfigMessageHolddownCount_Object = MibTableColumn
cApsConfigMessageHolddownCount = _CApsConfigMessageHolddownCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 8),
    _CApsConfigMessageHolddownCount_Type()
)
cApsConfigMessageHolddownCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigMessageHolddownCount.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMessageHolddownCount.setDescription("The value specified in this object applies when the value of cApsStatusMessageTransport is 'dcc', 'ip', or 'osc'. The maximum number of APS messages that can be sent within one cApsConfigMessageHolddown interval. ")


class _CApsConfigMessageMaxInterval_Type(Integer32):
    """Custom type cApsConfigMessageMaxInterval based on Integer32"""
    defaultValue = 15000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 120000),
    )


_CApsConfigMessageMaxInterval_Type.__name__ = "Integer32"
_CApsConfigMessageMaxInterval_Object = MibTableColumn
cApsConfigMessageMaxInterval = _CApsConfigMessageMaxInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 9),
    _CApsConfigMessageMaxInterval_Type()
)
cApsConfigMessageMaxInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigMessageMaxInterval.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMessageMaxInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cApsConfigMessageMaxInterval.setDescription("The value specified in this object applies when the value of cApsStatusMessageTransport is 'dcc', 'ip', or 'osc'. An APS message is sent unconditionally, whenever the amount of time specified by this object has elapsed since the last transmission of an APS message. ")


class _CApsConfigFarEndGroupName_Type(SnmpAdminString):
    """Custom type cApsConfigFarEndGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CApsConfigFarEndGroupName_Type.__name__ = "SnmpAdminString"
_CApsConfigFarEndGroupName_Object = MibTableColumn
cApsConfigFarEndGroupName = _CApsConfigFarEndGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 10),
    _CApsConfigFarEndGroupName_Type()
)
cApsConfigFarEndGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigFarEndGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigFarEndGroupName.setDescription("The value specified in this object applies when the value of cApsStatusMessageTransport is 'dcc', 'ip', or 'osc'. APS messages, used to support bidirectional or linear operation, can be sent out-of-band over an IP network. In this case, this object is used to specify the a textual name for the APS group at the far-end to which the message is being sent. ")


class _CApsConfigFarEndIpAddressType_Type(InetAddressType):
    """Custom type cApsConfigFarEndIpAddressType based on InetAddressType"""
    defaultValue = 1


_CApsConfigFarEndIpAddressType_Type.__name__ = "InetAddressType"
_CApsConfigFarEndIpAddressType_Object = MibTableColumn
cApsConfigFarEndIpAddressType = _CApsConfigFarEndIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 11),
    _CApsConfigFarEndIpAddressType_Type()
)
cApsConfigFarEndIpAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigFarEndIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigFarEndIpAddressType.setDescription("This object can be set only when the value of cApsConfigMessageTransport is 'ip'. This object specifies the type of IP address defined in cApsConfigFarEndIpAddress. ")
_CApsConfigFarEndIpAddress_Type = InetAddress
_CApsConfigFarEndIpAddress_Object = MibTableColumn
cApsConfigFarEndIpAddress = _CApsConfigFarEndIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 2, 1, 12),
    _CApsConfigFarEndIpAddress_Type()
)
cApsConfigFarEndIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cApsConfigFarEndIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigFarEndIpAddress.setDescription("This object can be set only when the value of cApsConfigMessageTransport is 'ip'. This object specifies the IP address of the far end, which is used as the destination address in APS messages transmitted by this network element. ")
_CApsStatusExtTable_Object = MibTable
cApsStatusExtTable = _CApsStatusExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 3)
)
if mibBuilder.loadTexts:
    cApsStatusExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusExtTable.setDescription("This table augments the cApsStatusTable. ")
_CApsStatusExtEntry_Object = MibTableRow
cApsStatusExtEntry = _CApsStatusExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cApsStatusExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusExtEntry.setDescription("A conceptual row in the cApsStatusExtTable. ")
_CApsStatusCdlApsBytesRcv_Type = CdlApsBytes
_CApsStatusCdlApsBytesRcv_Object = MibTableColumn
cApsStatusCdlApsBytesRcv = _CApsStatusCdlApsBytesRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 3, 1, 1),
    _CApsStatusCdlApsBytesRcv_Type()
)
cApsStatusCdlApsBytesRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsStatusCdlApsBytesRcv.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusCdlApsBytesRcv.setDescription("The current value of the APS bytes received on the protection channel. This object applies only to CDL interfaces. This is equivalent to cApsStatusK1K2Rcv for SONET. ")
_CApsStatusCdlApsBytesTrans_Type = CdlApsBytes
_CApsStatusCdlApsBytesTrans_Object = MibTableColumn
cApsStatusCdlApsBytesTrans = _CApsStatusCdlApsBytesTrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 3, 1, 2),
    _CApsStatusCdlApsBytesTrans_Type()
)
cApsStatusCdlApsBytesTrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsStatusCdlApsBytesTrans.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusCdlApsBytesTrans.setDescription("The current value of the APS bytes transmitted on the protection channel. This object applies only to CDL interfaces. This is equivalent to cApsStatusK1K2Trans for SONET. ")
_CApsStatusMessageTransport_Type = CApsMessageTransport
_CApsStatusMessageTransport_Object = MibTableColumn
cApsStatusMessageTransport = _CApsStatusMessageTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 3, 1, 3),
    _CApsStatusMessageTransport_Type()
)
cApsStatusMessageTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsStatusMessageTransport.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusMessageTransport.setDescription("This object specifies the type of transport currently being used for exchange of APS protocol messages. The value of this object is the same as the value specified in the cApsConfigMessageTransport object, except when the value of that object is 'autoSelect'. In that case, the type of transport that has been automatically selected is indicated by this object. ")
_CApsChanStatusExtTable_Object = MibTable
cApsChanStatusExtTable = _CApsChanStatusExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 4)
)
if mibBuilder.loadTexts:
    cApsChanStatusExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanStatusExtTable.setDescription("This table augments the cApsChanStatusTable. ")
_CApsChanStatusExtEntry_Object = MibTableRow
cApsChanStatusExtEntry = _CApsChanStatusExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cApsChanStatusExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanStatusExtEntry.setDescription("A conceptual row in the cApsChanStatusExtTable. ")
_CApsChanStatusExtRequest_Type = CApsK1K2
_CApsChanStatusExtRequest_Object = MibTableColumn
cApsChanStatusExtRequest = _CApsChanStatusExtRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 4, 1, 1),
    _CApsChanStatusExtRequest_Type()
)
cApsChanStatusExtRequest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsChanStatusExtRequest.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanStatusExtRequest.setDescription("The highest priority local request for a channel in an APS group. This object uses only the 'Type of Request' part (bits 1-4) of the K1 byte. ")
_CApsChanConfigExtTable_Object = MibTable
cApsChanConfigExtTable = _CApsChanConfigExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 5)
)
if mibBuilder.loadTexts:
    cApsChanConfigExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanConfigExtTable.setDescription("This table augments the cApsChanConfigTable. ")
_CApsChanConfigExtEntry_Object = MibTableRow
cApsChanConfigExtEntry = _CApsChanConfigExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cApsChanConfigExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanConfigExtEntry.setDescription("A conceptual row in the cApsChanConfigExtTable. ")
_CApsChanConfigReflectorMode_Type = TruthValue
_CApsChanConfigReflectorMode_Object = MibTableColumn
cApsChanConfigReflectorMode = _CApsChanConfigReflectorMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 5, 1, 1),
    _CApsChanConfigReflectorMode_Type()
)
cApsChanConfigReflectorMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsChanConfigReflectorMode.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanConfigReflectorMode.setDescription("Indicates whether the channel is in reflector mode or not. Reflector mode establishes a communication channel between the local PTE and the remote PTE at the other end of the SONET path. This object has a value of true(1), if reflector mode is configured and a value of false(2), if the reflector mode is not configured on the channel. ")
_CApsChanAssociationTable_Object = MibTable
cApsChanAssociationTable = _CApsChanAssociationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6)
)
if mibBuilder.loadTexts:
    cApsChanAssociationTable.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationTable.setDescription("This table lists the configured IP address of the protect/working interfaces. ")
_CApsChanAssociationEntry_Object = MibTableRow
cApsChanAssociationEntry = _CApsChanAssociationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6, 1)
)
cApsChanAssociationEntry.setIndexNames(
    (0, "CISCO-APS-EXT-MIB", "cApsChanAssociationGroupName"),
    (0, "CISCO-APS-EXT-MIB", "cApsChanAssociationNumber"),
    (0, "CISCO-APS-EXT-MIB", "cApsChanAssociationMapNumber"),
)
if mibBuilder.loadTexts:
    cApsChanAssociationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationEntry.setDescription("A conceptual row in cApsChanAssociationTable. ")


class _CApsChanAssociationGroupName_Type(SnmpAdminString):
    """Custom type cApsChanAssociationGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CApsChanAssociationGroupName_Type.__name__ = "SnmpAdminString"
_CApsChanAssociationGroupName_Object = MibTableColumn
cApsChanAssociationGroupName = _CApsChanAssociationGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6, 1, 1),
    _CApsChanAssociationGroupName_Type()
)
cApsChanAssociationGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cApsChanAssociationGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationGroupName.setDescription("A textual name for the APS group which this channel is included in. ")
_CApsChanAssociationNumber_Type = CApsChannelConfigNumber
_CApsChanAssociationNumber_Object = MibTableColumn
cApsChanAssociationNumber = _CApsChanAssociationNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6, 1, 2),
    _CApsChanAssociationNumber_Type()
)
cApsChanAssociationNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cApsChanAssociationNumber.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationNumber.setDescription("This field is set to a unique working/protection channel number within an APS group. The value 0 indicates the null channel. The values 1-14 define a working channel. ")
_CApsChanAssociationMapNumber_Type = CApsChannelConfigNumber
_CApsChanAssociationMapNumber_Object = MibTableColumn
cApsChanAssociationMapNumber = _CApsChanAssociationMapNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6, 1, 3),
    _CApsChanAssociationMapNumber_Type()
)
cApsChanAssociationMapNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cApsChanAssociationMapNumber.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationMapNumber.setDescription("This field is set to the associated working/protection channel number corresponding to the field cApsChanAssociationNumber within an APS group. The value 0 indicates the null channel. The values 1-14 define a working channel. ")
_CApsChanAssociationIpAddressType_Type = InetAddressType
_CApsChanAssociationIpAddressType_Object = MibTableColumn
cApsChanAssociationIpAddressType = _CApsChanAssociationIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6, 1, 4),
    _CApsChanAssociationIpAddressType_Type()
)
cApsChanAssociationIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsChanAssociationIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationIpAddressType.setDescription(" This object specifies the type of IP address defined in cApsChanAssociationIpAddress. ")
_CApsChanAssociationIpAddress_Type = InetAddress
_CApsChanAssociationIpAddress_Object = MibTableColumn
cApsChanAssociationIpAddress = _CApsChanAssociationIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 1, 6, 1, 5),
    _CApsChanAssociationIpAddress_Type()
)
cApsChanAssociationIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cApsChanAssociationIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationIpAddress.setDescription("IP Address of the working/protection channel. If cApsChanAssociationNumber represents a working channel number, this object indicates the IP Address of the associated protection channel. If cApsChanAssociationNumber represents a protection channel number, this object indicates the IP Address of the associated working channel. ")
_CApsExtMIBConformance_ObjectIdentity = ObjectIdentity
cApsExtMIBConformance = _CApsExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2)
)
_CApsExtGroups_ObjectIdentity = ObjectIdentity
cApsExtGroups = _CApsExtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1)
)
_CApsExtCompliances_ObjectIdentity = ObjectIdentity
cApsExtCompliances = _CApsExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 2)
)
cApsConfigEntry.registerAugmentions(
    ("CISCO-APS-EXT-MIB",
     "cApsConfigExtEntry")
)
cApsConfigExtEntry.setIndexNames(*cApsConfigEntry.getIndexNames())
cApsStatusEntry.registerAugmentions(
    ("CISCO-APS-EXT-MIB",
     "cApsStatusExtEntry")
)
cApsStatusExtEntry.setIndexNames(*cApsStatusEntry.getIndexNames())
cApsChanStatusEntry.registerAugmentions(
    ("CISCO-APS-EXT-MIB",
     "cApsChanStatusExtEntry")
)
cApsChanStatusExtEntry.setIndexNames(*cApsChanStatusEntry.getIndexNames())
cApsChanConfigEntry.registerAugmentions(
    ("CISCO-APS-EXT-MIB",
     "cApsChanConfigExtEntry")
)
cApsChanConfigExtEntry.setIndexNames(*cApsChanConfigEntry.getIndexNames())

# Managed Objects groups

cApsNotifiesEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 1)
)
cApsNotifiesEnableGroup.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsNotifiesEnable")
)
if mibBuilder.loadTexts:
    cApsNotifiesEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cApsNotifiesEnableGroup.setDescription("A managed object that controls the generation of APS-related notifications defined in the CISCO-APS-MIB. ")

cApsConfigPathExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 2)
)
cApsConfigPathExt.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsConfigSpan")
)
if mibBuilder.loadTexts:
    cApsConfigPathExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigPathExt.setDescription("An augmentation to cApsConfigTable objects providing configuration information applicable to path APS architectures. ")

cApsConfigYcableExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 3)
)
cApsConfigYcableExt.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsConfigYcable")
)
if mibBuilder.loadTexts:
    cApsConfigYcableExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigYcableExt.setDescription("An augmentation to cApsConfigTable objects providing configuration information applicable to APS groups when Y cable protection is supported. ")

cApsConfigSearchExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 4)
)
cApsConfigSearchExt.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsConfigMinSearchUpInterval"),
        ("CISCO-APS-EXT-MIB", "cApsConfigMaxSearchUpInterval"))
)
if mibBuilder.loadTexts:
    cApsConfigSearchExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigSearchExt.setDescription("An augmentation to cApsConfigTable objects providing configuration information applicable to APS groups in which the standby interface is not monitored. ")

cApsStatusCdlExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 5)
)
cApsStatusCdlExt.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsStatusCdlApsBytesRcv"),
        ("CISCO-APS-EXT-MIB", "cApsStatusCdlApsBytesTrans"))
)
if mibBuilder.loadTexts:
    cApsStatusCdlExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusCdlExt.setDescription("An augmentation to cApsStatusTable objects providing status information applicable to APS groups for CDL. ")

cApsConfigSwitchoverTimerExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 6)
)
cApsConfigSwitchoverTimerExt.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsConfigSwitchoverEnableInterval")
)
if mibBuilder.loadTexts:
    cApsConfigSwitchoverTimerExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigSwitchoverTimerExt.setDescription("An augmentation to cApsConfigTable objects providing configuration information to prevent quick successive switchovers. ")

cApsConfigMessageExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 7)
)
cApsConfigMessageExt.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsConfigMessageTransport"),
        ("CISCO-APS-EXT-MIB", "cApsConfigMessageHolddown"),
        ("CISCO-APS-EXT-MIB", "cApsConfigMessageHolddownCount"),
        ("CISCO-APS-EXT-MIB", "cApsConfigMessageMaxInterval"),
        ("CISCO-APS-EXT-MIB", "cApsConfigFarEndGroupName"))
)
if mibBuilder.loadTexts:
    cApsConfigMessageExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigMessageExt.setDescription("An augmentation to cApsConfigTable objects providing configuration information applicable to message transport used to exchange APS protocol messages. ")

cApsConfigIPExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 8)
)
cApsConfigIPExt.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsConfigFarEndIpAddressType"),
        ("CISCO-APS-EXT-MIB", "cApsConfigFarEndIpAddress"))
)
if mibBuilder.loadTexts:
    cApsConfigIPExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsConfigIPExt.setDescription("An augmentation to cApsConfigTable objects providing configuration information applicable to APS groups communicating over IP. ")

cApsStatusMessageExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 9)
)
cApsStatusMessageExt.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsStatusMessageTransport")
)
if mibBuilder.loadTexts:
    cApsStatusMessageExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsStatusMessageExt.setDescription("An augmentation to cApsStatusTable objects providing status information applicable to message transport used to exchange APS protocol messages. ")

cApsChanStatusRequestExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 10)
)
cApsChanStatusRequestExt.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsChanStatusExtRequest")
)
if mibBuilder.loadTexts:
    cApsChanStatusRequestExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanStatusRequestExt.setDescription("An augmentation to cApsChanStatusTable objects providing additional status information for channels in APS groups. ")

cApsChanConfigExt = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 11)
)
cApsChanConfigExt.setObjects(
    ("CISCO-APS-EXT-MIB", "cApsChanConfigReflectorMode")
)
if mibBuilder.loadTexts:
    cApsChanConfigExt.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanConfigExt.setDescription("An augmentation to cApsChanConfigTable objects providing configuration information of channels in APS groups. ")

cApsChanAssociationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 1, 12)
)
cApsChanAssociationGroup.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsChanAssociationIpAddressType"),
        ("CISCO-APS-EXT-MIB", "cApsChanAssociationIpAddress"))
)
if mibBuilder.loadTexts:
    cApsChanAssociationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cApsChanAssociationGroup.setDescription("cApsChanAssociationTable object provides for all protection/working channels, the associated working/protection channel IP address.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cApsExtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 2, 1)
)
cApsExtCompliance.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsNotifiesEnableGroup"),
        ("CISCO-APS-EXT-MIB", "cApsConfigPathExt"))
)
if mibBuilder.loadTexts:
    cApsExtCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cApsExtCompliance.setDescription("The compliance statement for augmented APS groups.")

cApsExtCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 2, 2)
)
cApsExtCompliance2.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsNotifiesEnableGroup"),
        ("CISCO-APS-EXT-MIB", "cApsConfigPathExt"))
)
if mibBuilder.loadTexts:
    cApsExtCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cApsExtCompliance2.setDescription("The compliance statement for augmented APS groups.")

cApsExtComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 72, 2, 2, 3)
)
cApsExtComplianceRev1.setObjects(
      *(("CISCO-APS-EXT-MIB", "cApsChanConfigExt"),
        ("CISCO-APS-EXT-MIB", "cApsChanAssociationGroup"))
)
if mibBuilder.loadTexts:
    cApsExtComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cApsExtComplianceRev1.setDescription("The compliance statement for augmented APS groups. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-APS-EXT-MIB",
    **{"CdlApsBytes": CdlApsBytes,
       "CApsMessageTransport": CApsMessageTransport,
       "CApsChannelConfigNumber": CApsChannelConfigNumber,
       "cApsExtMIB": cApsExtMIB,
       "cApsExtMIBObjects": cApsExtMIBObjects,
       "cApsNotifiesEnable": cApsNotifiesEnable,
       "cApsConfigExtTable": cApsConfigExtTable,
       "cApsConfigExtEntry": cApsConfigExtEntry,
       "cApsConfigSpan": cApsConfigSpan,
       "cApsConfigYcable": cApsConfigYcable,
       "cApsConfigMinSearchUpInterval": cApsConfigMinSearchUpInterval,
       "cApsConfigMaxSearchUpInterval": cApsConfigMaxSearchUpInterval,
       "cApsConfigSwitchoverEnableInterval": cApsConfigSwitchoverEnableInterval,
       "cApsConfigMessageTransport": cApsConfigMessageTransport,
       "cApsConfigMessageHolddown": cApsConfigMessageHolddown,
       "cApsConfigMessageHolddownCount": cApsConfigMessageHolddownCount,
       "cApsConfigMessageMaxInterval": cApsConfigMessageMaxInterval,
       "cApsConfigFarEndGroupName": cApsConfigFarEndGroupName,
       "cApsConfigFarEndIpAddressType": cApsConfigFarEndIpAddressType,
       "cApsConfigFarEndIpAddress": cApsConfigFarEndIpAddress,
       "cApsStatusExtTable": cApsStatusExtTable,
       "cApsStatusExtEntry": cApsStatusExtEntry,
       "cApsStatusCdlApsBytesRcv": cApsStatusCdlApsBytesRcv,
       "cApsStatusCdlApsBytesTrans": cApsStatusCdlApsBytesTrans,
       "cApsStatusMessageTransport": cApsStatusMessageTransport,
       "cApsChanStatusExtTable": cApsChanStatusExtTable,
       "cApsChanStatusExtEntry": cApsChanStatusExtEntry,
       "cApsChanStatusExtRequest": cApsChanStatusExtRequest,
       "cApsChanConfigExtTable": cApsChanConfigExtTable,
       "cApsChanConfigExtEntry": cApsChanConfigExtEntry,
       "cApsChanConfigReflectorMode": cApsChanConfigReflectorMode,
       "cApsChanAssociationTable": cApsChanAssociationTable,
       "cApsChanAssociationEntry": cApsChanAssociationEntry,
       "cApsChanAssociationGroupName": cApsChanAssociationGroupName,
       "cApsChanAssociationNumber": cApsChanAssociationNumber,
       "cApsChanAssociationMapNumber": cApsChanAssociationMapNumber,
       "cApsChanAssociationIpAddressType": cApsChanAssociationIpAddressType,
       "cApsChanAssociationIpAddress": cApsChanAssociationIpAddress,
       "cApsExtMIBConformance": cApsExtMIBConformance,
       "cApsExtGroups": cApsExtGroups,
       "cApsNotifiesEnableGroup": cApsNotifiesEnableGroup,
       "cApsConfigPathExt": cApsConfigPathExt,
       "cApsConfigYcableExt": cApsConfigYcableExt,
       "cApsConfigSearchExt": cApsConfigSearchExt,
       "cApsStatusCdlExt": cApsStatusCdlExt,
       "cApsConfigSwitchoverTimerExt": cApsConfigSwitchoverTimerExt,
       "cApsConfigMessageExt": cApsConfigMessageExt,
       "cApsConfigIPExt": cApsConfigIPExt,
       "cApsStatusMessageExt": cApsStatusMessageExt,
       "cApsChanStatusRequestExt": cApsChanStatusRequestExt,
       "cApsChanConfigExt": cApsChanConfigExt,
       "cApsChanAssociationGroup": cApsChanAssociationGroup,
       "cApsExtCompliances": cApsExtCompliances,
       "cApsExtCompliance": cApsExtCompliance,
       "cApsExtCompliance2": cApsExtCompliance2,
       "cApsExtComplianceRev1": cApsExtComplianceRev1}
)
