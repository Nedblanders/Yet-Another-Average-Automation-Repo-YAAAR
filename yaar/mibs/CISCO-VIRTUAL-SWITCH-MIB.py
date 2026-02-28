# SNMP MIB module (CISCO-VIRTUAL-SWITCH-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VIRTUAL-SWITCH-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:52 2026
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVirtualSwitchMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388)
)
if mibBuilder.loadTexts:
    ciscoVirtualSwitchMIB.setRevisions(
        ("2015-03-04 00:00",
         "2012-04-10 00:00",
         "2010-01-21 00:00",
         "2007-09-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVirtualSwitchMIB.setLastUpdated("201503040000Z")
if mibBuilder.loadTexts:
    ciscoVirtualSwitchMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVirtualSwitchMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVirtualSwitchMIB.setDescription("This MIB module defines the managed objects that support the virtual switch architecture. The virtual switch concept combines several individual distributed physical switches together to build a single logical management point. The core switches are the control point for a virtual switch, all the traffic is forwarded and distributed in the core switches, including control and data traffic. The core switches are connected through a dedicated ether channel called Virtual Switch Link (VSL) that is used for both control traffic as well as some data traffic to provide the traffic load sharing and switch redundancy between the physical chassis. One or multiple core switches can be supported in the virtual switch architecture, but only one core called 'active core' switch can be active to manage the traffic. The other is called 'standby core' switch as redundancy if there is. The concept of virtual switch is to collect many physical switches chassis together to form a single management unit to simplify the whole network architecture.")


# Types definitions


# TEXTUAL-CONVENTIONS



class VSSwitchID(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An integer value that uniquely identifies a physical chassis in the virtual switch architecture. 0 means no switch ID configured for this switch. It implies the switch is in the standalone mode and not part of the virtual switch architecture."


class VSSwitchCapability(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("standalone", 0),
          ("core", 1))
    )
    if mibBuilder.loadTexts:
        description = "Indication of the switch roles that can be supported on the chassis device. standalone : it means this chassis device can be a regular switch which is not a part of virtual switch architecture. core : it means this chassis device can be a core switch, active or standby, in the virtual switch architecture."


class VSSwitchMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("standalone", 1),
          ("multiNode", 2))
    )

    if mibBuilder.loadTexts:
        description = "The switch mode of the chassis device in the virtual switch environment or a chassis can also be a standalone device. standalone : it means this chassis device is not in a part of the virtual switch environment, it is a standalone switch. multiNode: it means this chassis device is in a part of the virtual switch environment. Only a switch with the capability to be a 'core' switch could be configured to multiNode(2)."


class VSSwitchRole(TextualConvention, Integer32):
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
        *(("standalone", 1),
          ("active", 2),
          ("standby", 3))
    )

    if mibBuilder.loadTexts:
        description = "The role of the chassis device. standalone : it means this chassis device is not a part of the virtual switch, it is a standalone switch. active : it means this chassis device is an active core switch in the virtual switch architecture. standby : it means this chassis device is a standby core switch in the virtual switch architecture."


class VSConnectStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )

    if mibBuilder.loadTexts:
        description = "A textual convention to indicate the connection status of a link."


# MIB Managed Objects in the order of their OIDs

_CiscoVirtualSwitchMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVirtualSwitchMIBNotifs = _CiscoVirtualSwitchMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 0)
)
_CiscoVirtualSwitchMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVirtualSwitchMIBObjects = _CiscoVirtualSwitchMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1)
)
_CvsGlobalObjects_ObjectIdentity = ObjectIdentity
cvsGlobalObjects = _CvsGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1)
)
_CvsDomain_Type = Unsigned32
_CvsDomain_Object = MibScalar
cvsDomain = _CvsDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1, 1),
    _CvsDomain_Type()
)
cvsDomain.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsDomain.setStatus("current")
if mibBuilder.loadTexts:
    cvsDomain.setDescription("The virtual switch domain identifier to recognize a virtual switch domain. Only Switches with the same domain number can be in the same virtual switch. 0 means no switch domain configured.")
_CvsSwitchID_Type = VSSwitchID
_CvsSwitchID_Object = MibScalar
cvsSwitchID = _CvsSwitchID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1, 2),
    _CvsSwitchID_Type()
)
cvsSwitchID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsSwitchID.setStatus("current")
if mibBuilder.loadTexts:
    cvsSwitchID.setDescription("The unique ID which is assigned to the current switch for identifying this physical chassis as a core switch in the virtual switch architecture. 0 means no switch ID configured.")
_CvsSwitchCapability_Type = VSSwitchCapability
_CvsSwitchCapability_Object = MibScalar
cvsSwitchCapability = _CvsSwitchCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1, 3),
    _CvsSwitchCapability_Type()
)
cvsSwitchCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsSwitchCapability.setStatus("current")
if mibBuilder.loadTexts:
    cvsSwitchCapability.setDescription("The capability of the switch can be. A physical chassis can be a standalone switch in the normal environment or a switch which is part of the virtual switch architecture.")
_CvsSwitchMode_Type = VSSwitchMode
_CvsSwitchMode_Object = MibScalar
cvsSwitchMode = _CvsSwitchMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1, 4),
    _CvsSwitchMode_Type()
)
cvsSwitchMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsSwitchMode.setStatus("current")
if mibBuilder.loadTexts:
    cvsSwitchMode.setDescription("Converting a standalone switch in the regular switch architecture to a switch in the virtual switch architecture. Or converting a switch in the virtual switch architecture to a standalone switch in the regular switch architecture. And the value of this object can only be set to one of mode where the corresponding bits in cvsSwitchCapability is set. To prevent vague switch status, this action will not only change the switch mode, but also reload the device automatically to activate to the new switch mode.")
_CvsSwitchConvertingStatus_Type = TruthValue
_CvsSwitchConvertingStatus_Object = MibScalar
cvsSwitchConvertingStatus = _CvsSwitchConvertingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1, 5),
    _CvsSwitchConvertingStatus_Type()
)
cvsSwitchConvertingStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsSwitchConvertingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvsSwitchConvertingStatus.setDescription("Indicating whether the switch is in the process of converting the mode of switch which is specified in the object cvsSwitchMode. true(1) : the switch is in converting the switch mode. false(2) : the switch is not in converting the switch mode.")
_CvsVSLChangeNotifEnable_Type = TruthValue
_CvsVSLChangeNotifEnable_Object = MibScalar
cvsVSLChangeNotifEnable = _CvsVSLChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 1, 6),
    _CvsVSLChangeNotifEnable_Type()
)
cvsVSLChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsVSLChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLChangeNotifEnable.setDescription("Enable or disable the generation of cvsVSLConnectionChangeNotif notification.")
_CvsChassisObjects_ObjectIdentity = ObjectIdentity
cvsChassisObjects = _CvsChassisObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2)
)
_CvsCoreSwitchConfigTable_Object = MibTable
cvsCoreSwitchConfigTable = _CvsCoreSwitchConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvsCoreSwitchConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchConfigTable.setDescription("This table describes the configuration information for the core switches to select the active or standby core switches in the virtual switch architecture. If cvsDomain or cvsSwitchID objects are configured to 0, this table is not instantiated.")
_CvsCoreSwitchConfigEntry_Object = MibTableRow
cvsCoreSwitchConfigEntry = _CvsCoreSwitchConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 1, 1)
)
cvsCoreSwitchConfigEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchID"),
)
if mibBuilder.loadTexts:
    cvsCoreSwitchConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchConfigEntry.setDescription("An entry describes the configuration for a core switch information in the virtual switch architecture.")
_CvsCoreSwitchID_Type = VSSwitchID
_CvsCoreSwitchID_Object = MibTableColumn
cvsCoreSwitchID = _CvsCoreSwitchID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 1, 1, 1),
    _CvsCoreSwitchID_Type()
)
cvsCoreSwitchID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvsCoreSwitchID.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchID.setDescription("The switch number as an identifier for a core switch. If the priority value is the same, the higher switch number has the precedence to be the active core switch.")
_CvsCoreSwitchPriority_Type = Unsigned32
_CvsCoreSwitchPriority_Object = MibTableColumn
cvsCoreSwitchPriority = _CvsCoreSwitchPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 1, 1, 2),
    _CvsCoreSwitchPriority_Type()
)
cvsCoreSwitchPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsCoreSwitchPriority.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchPriority.setDescription("The configured priority information for this core switch. This priority value will be used to choose active or standby core switch. The core switch with the higher numerical value will be more desirable to be chosen as an active core switch.")
_CvsCoreSwitchPreempt_Type = TruthValue
_CvsCoreSwitchPreempt_Object = MibTableColumn
cvsCoreSwitchPreempt = _CvsCoreSwitchPreempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 1, 1, 3),
    _CvsCoreSwitchPreempt_Type()
)
cvsCoreSwitchPreempt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsCoreSwitchPreempt.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchPreempt.setDescription("The configured preemption information for this core switch. This configuration will enable or disable the preemption of choosing the active core with higher priority.")
_CvsCoreSwitchLocation_Type = SnmpAdminString
_CvsCoreSwitchLocation_Object = MibTableColumn
cvsCoreSwitchLocation = _CvsCoreSwitchLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 1, 1, 4),
    _CvsCoreSwitchLocation_Type()
)
cvsCoreSwitchLocation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsCoreSwitchLocation.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchLocation.setDescription("The configured location for this core switch.")
_CvsChassisTable_Object = MibTable
cvsChassisTable = _CvsChassisTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cvsChassisTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsChassisTable.setDescription("This table describes the information of the devices listed in the ENTITY-MIB entPhysicalTable in the virtual switch architecture, whose entPhysicalClass is chassis(3). This table will only be instantiated when the value of cvsSwitchMode is 'multiNode' in the virtual switch architecture.")
_CvsChassisEntry_Object = MibTableRow
cvsChassisEntry = _CvsChassisEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 2, 1)
)
cvsChassisEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cvsChassisEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsChassisEntry.setDescription("An entry describes the present chassis information in the virtual switch architecture.")
_CvsChassisSwitchID_Type = VSSwitchID
_CvsChassisSwitchID_Object = MibTableColumn
cvsChassisSwitchID = _CvsChassisSwitchID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 2, 1, 1),
    _CvsChassisSwitchID_Type()
)
cvsChassisSwitchID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsChassisSwitchID.setStatus("current")
if mibBuilder.loadTexts:
    cvsChassisSwitchID.setDescription("The unique switch ID which is assigned for identifying a chassis in the virtual switch architecture.")
_CvsChassisRole_Type = VSSwitchRole
_CvsChassisRole_Object = MibTableColumn
cvsChassisRole = _CvsChassisRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 2, 1, 2),
    _CvsChassisRole_Type()
)
cvsChassisRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsChassisRole.setStatus("current")
if mibBuilder.loadTexts:
    cvsChassisRole.setDescription("This object indicates the role of this chassis in the virtual switch architecture.")
_CvsChassisUpTime_Type = TimeStamp
_CvsChassisUpTime_Object = MibTableColumn
cvsChassisUpTime = _CvsChassisUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 2, 2, 1, 3),
    _CvsChassisUpTime_Type()
)
cvsChassisUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsChassisUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cvsChassisUpTime.setDescription("The time (in hundredths of a second) since the chassis device was last re-initialized.")
_CvsVSLObjects_ObjectIdentity = ObjectIdentity
cvsVSLObjects = _CvsVSLObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3)
)
_CvsVSLConnectionTable_Object = MibTable
cvsVSLConnectionTable = _CvsVSLConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cvsVSLConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLConnectionTable.setDescription("This table contains the VSLs (Virtual Switch Link) connection information of the core switches. A bundle link is a collection of two or more physical point-to-point links which are combined to form one logical link. A VSL is a bundle link which spans the core switch to connect to another core switch in the virtual switch.")
_CvsVSLConnectionEntry_Object = MibTableRow
cvsVSLConnectionEntry = _CvsVSLConnectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1)
)
cvsVSLConnectionEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLChannelIfindex"),
)
if mibBuilder.loadTexts:
    cvsVSLConnectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLConnectionEntry.setDescription("The entry contains connections information of the VSL channel interfaces between the core switches.")
_CvsVSLChannelIfindex_Type = InterfaceIndex
_CvsVSLChannelIfindex_Object = MibTableColumn
cvsVSLChannelIfindex = _CvsVSLChannelIfindex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 1),
    _CvsVSLChannelIfindex_Type()
)
cvsVSLChannelIfindex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvsVSLChannelIfindex.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLChannelIfindex.setDescription("The interface index of the VSL channel interface in the core switch to be used for the VSL.")
_CvsVSLCoreSwitchID_Type = VSSwitchID
_CvsVSLCoreSwitchID_Object = MibTableColumn
cvsVSLCoreSwitchID = _CvsVSLCoreSwitchID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 2),
    _CvsVSLCoreSwitchID_Type()
)
cvsVSLCoreSwitchID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvsVSLCoreSwitchID.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLCoreSwitchID.setDescription("The switch ID will be used to form the VSL.")
_CvsVSLConnectOperStatus_Type = VSConnectStatus
_CvsVSLConnectOperStatus_Object = MibTableColumn
cvsVSLConnectOperStatus = _CvsVSLConnectOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 3),
    _CvsVSLConnectOperStatus_Type()
)
cvsVSLConnectOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLConnectOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLConnectOperStatus.setDescription("This object indicates the operational status of the VSL connection.")
_CvsVSLLastConnectionStateChange_Type = DateAndTime
_CvsVSLLastConnectionStateChange_Object = MibTableColumn
cvsVSLLastConnectionStateChange = _CvsVSLLastConnectionStateChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 4),
    _CvsVSLLastConnectionStateChange_Type()
)
cvsVSLLastConnectionStateChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLLastConnectionStateChange.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLLastConnectionStateChange.setDescription("The last time when the VSL connection was changed from up to down or down to up.")
_CvsVSLConfiguredPortCount_Type = Unsigned32
_CvsVSLConfiguredPortCount_Object = MibTableColumn
cvsVSLConfiguredPortCount = _CvsVSLConfiguredPortCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 5),
    _CvsVSLConfiguredPortCount_Type()
)
cvsVSLConfiguredPortCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLConfiguredPortCount.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLConfiguredPortCount.setDescription("The number of configured ports for this VSL.")
_CvsVSLOperationalPortCount_Type = Unsigned32
_CvsVSLOperationalPortCount_Object = MibTableColumn
cvsVSLOperationalPortCount = _CvsVSLOperationalPortCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 6),
    _CvsVSLOperationalPortCount_Type()
)
cvsVSLOperationalPortCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLOperationalPortCount.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLOperationalPortCount.setDescription("The number of operational ports for this VSL.")
_CvsVSLConnectionRowStatus_Type = RowStatus
_CvsVSLConnectionRowStatus_Object = MibTableColumn
cvsVSLConnectionRowStatus = _CvsVSLConnectionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 1, 1, 7),
    _CvsVSLConnectionRowStatus_Type()
)
cvsVSLConnectionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvsVSLConnectionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLConnectionRowStatus.setDescription("This object is a conceptual row entry that allows creating or removing entries in or from the cvsVSLConnectionTable. Creating an entry in this table means building the VSL connection and removing an entry means to remove the VSL connection.")
_CvsVSLStatsTable_Object = MibTable
cvsVSLStatsTable = _CvsVSLStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cvsVSLStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLStatsTable.setDescription("This table contains the VSL (Virtual Switch Link) connection statistics information between the core switches in the virtual switch architecture. This table will only show the statistics information for the channel interface in the active core switch.")
_CvsVSLStatsEntry_Object = MibTableRow
cvsVSLStatsEntry = _CvsVSLStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1)
)
cvsVSLStatsEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLChannelIfindex"),
)
if mibBuilder.loadTexts:
    cvsVSLStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLStatsEntry.setDescription("The entry contains transmitting and receiving statistics information of the VSL channel interface in the active core switch.")
_CvsVSLTxTotalPkts_Type = Counter32
_CvsVSLTxTotalPkts_Object = MibTableColumn
cvsVSLTxTotalPkts = _CvsVSLTxTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 1),
    _CvsVSLTxTotalPkts_Type()
)
cvsVSLTxTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxTotalPkts.setDescription("The total number of transmitted packets.")
_CvsVSLTxErrorPkts_Type = Counter32
_CvsVSLTxErrorPkts_Object = MibTableColumn
cvsVSLTxErrorPkts = _CvsVSLTxErrorPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 2),
    _CvsVSLTxErrorPkts_Type()
)
cvsVSLTxErrorPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxErrorPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxErrorPkts.setDescription("The number of transmitted error packets.")
_CvsVSLTxChksumErrPkts_Type = Counter32
_CvsVSLTxChksumErrPkts_Object = MibTableColumn
cvsVSLTxChksumErrPkts = _CvsVSLTxChksumErrPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 3),
    _CvsVSLTxChksumErrPkts_Type()
)
cvsVSLTxChksumErrPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxChksumErrPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxChksumErrPkts.setDescription("The number of transmitted packets with checksum error.")
_CvsVSLRxTotalPkts_Type = Counter32
_CvsVSLRxTotalPkts_Object = MibTableColumn
cvsVSLRxTotalPkts = _CvsVSLRxTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 4),
    _CvsVSLRxTotalPkts_Type()
)
cvsVSLRxTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxTotalPkts.setDescription("The total number of received packets.")
_CvsVSLRxErrorPkts_Type = Counter32
_CvsVSLRxErrorPkts_Object = MibTableColumn
cvsVSLRxErrorPkts = _CvsVSLRxErrorPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 5),
    _CvsVSLRxErrorPkts_Type()
)
cvsVSLRxErrorPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxErrorPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxErrorPkts.setDescription("The number of received error packets.")
_CvsVSLRxChksumErrPkts_Type = Counter32
_CvsVSLRxChksumErrPkts_Object = MibTableColumn
cvsVSLRxChksumErrPkts = _CvsVSLRxChksumErrPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 6),
    _CvsVSLRxChksumErrPkts_Type()
)
cvsVSLRxChksumErrPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxChksumErrPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxChksumErrPkts.setDescription("The number of received packets with checksum error.")
_CvsVSLTxLmpPkts_Type = Counter64
_CvsVSLTxLmpPkts_Object = MibTableColumn
cvsVSLTxLmpPkts = _CvsVSLTxLmpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 7),
    _CvsVSLTxLmpPkts_Type()
)
cvsVSLTxLmpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxLmpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxLmpPkts.setDescription("The number of transmitted LMP (Link Maintenance Protocol) packets.")
_CvsVSLTxRrpPkts_Type = Counter64
_CvsVSLTxRrpPkts_Object = MibTableColumn
cvsVSLTxRrpPkts = _CvsVSLTxRrpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 8),
    _CvsVSLTxRrpPkts_Type()
)
cvsVSLTxRrpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxRrpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxRrpPkts.setDescription("The number of transmitted RRP (Role Resolution Protocol) packets.")
_CvsVSLTxPingPkts_Type = Counter64
_CvsVSLTxPingPkts_Object = MibTableColumn
cvsVSLTxPingPkts = _CvsVSLTxPingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 9),
    _CvsVSLTxPingPkts_Type()
)
cvsVSLTxPingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxPingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxPingPkts.setDescription("The number of transmitted VSL PING packets.")
_CvsVSLTxProtoPkts_Type = Counter64
_CvsVSLTxProtoPkts_Object = MibTableColumn
cvsVSLTxProtoPkts = _CvsVSLTxProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 10),
    _CvsVSLTxProtoPkts_Type()
)
cvsVSLTxProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxProtoPkts.setDescription("The number of transmitted protocol packets, such as ISSU's (In Service software Upgrade) protocol.")
_CvsVSLTxDataPkts_Type = Counter64
_CvsVSLTxDataPkts_Object = MibTableColumn
cvsVSLTxDataPkts = _CvsVSLTxDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 11),
    _CvsVSLTxDataPkts_Type()
)
cvsVSLTxDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxDataPkts.setDescription("The number of transmitted data packets, such as ISSU's .")
_CvsVSLTxAckPkts_Type = Counter64
_CvsVSLTxAckPkts_Object = MibTableColumn
cvsVSLTxAckPkts = _CvsVSLTxAckPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 12),
    _CvsVSLTxAckPkts_Type()
)
cvsVSLTxAckPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxAckPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxAckPkts.setDescription("The number of transmitted ACK (Acknowledge) packets.")
_CvsVSLRxLmpPkts_Type = Counter64
_CvsVSLRxLmpPkts_Object = MibTableColumn
cvsVSLRxLmpPkts = _CvsVSLRxLmpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 13),
    _CvsVSLRxLmpPkts_Type()
)
cvsVSLRxLmpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxLmpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxLmpPkts.setDescription("The number of received LMP packets.")
_CvsVSLRxRrpPkts_Type = Counter64
_CvsVSLRxRrpPkts_Object = MibTableColumn
cvsVSLRxRrpPkts = _CvsVSLRxRrpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 14),
    _CvsVSLRxRrpPkts_Type()
)
cvsVSLRxRrpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxRrpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxRrpPkts.setDescription("The number of received RRP packets.")
_CvsVSLRxPingPkts_Type = Counter64
_CvsVSLRxPingPkts_Object = MibTableColumn
cvsVSLRxPingPkts = _CvsVSLRxPingPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 15),
    _CvsVSLRxPingPkts_Type()
)
cvsVSLRxPingPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxPingPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxPingPkts.setDescription("The number of received VSL PING packets.")
_CvsVSLRxProtoPkts_Type = Counter64
_CvsVSLRxProtoPkts_Object = MibTableColumn
cvsVSLRxProtoPkts = _CvsVSLRxProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 16),
    _CvsVSLRxProtoPkts_Type()
)
cvsVSLRxProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxProtoPkts.setDescription("The number of received ISSU's protocol packets.")
_CvsVSLRxDataPkts_Type = Counter64
_CvsVSLRxDataPkts_Object = MibTableColumn
cvsVSLRxDataPkts = _CvsVSLRxDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 17),
    _CvsVSLRxDataPkts_Type()
)
cvsVSLRxDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxDataPkts.setDescription("The number of received ISSU's data packets.")
_CvsVSLRxAckPkts_Type = Counter64
_CvsVSLRxAckPkts_Object = MibTableColumn
cvsVSLRxAckPkts = _CvsVSLRxAckPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 18),
    _CvsVSLRxAckPkts_Type()
)
cvsVSLRxAckPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxAckPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxAckPkts.setDescription("The number of received ACK packets.")
_CvsVSLTxTotalEobcPkts_Type = Counter64
_CvsVSLTxTotalEobcPkts_Object = MibTableColumn
cvsVSLTxTotalEobcPkts = _CvsVSLTxTotalEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 19),
    _CvsVSLTxTotalEobcPkts_Type()
)
cvsVSLTxTotalEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxTotalEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxTotalEobcPkts.setDescription("The total number of transmitted EOBC (Ethernet Out-of-Band Channel) packets.")
_CvsVSLTxLmpEobcPkts_Type = Counter64
_CvsVSLTxLmpEobcPkts_Object = MibTableColumn
cvsVSLTxLmpEobcPkts = _CvsVSLTxLmpEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 20),
    _CvsVSLTxLmpEobcPkts_Type()
)
cvsVSLTxLmpEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxLmpEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxLmpEobcPkts.setDescription("The number of transmitted LMP EOBC packets.")
_CvsVSLTxRrpEobcPkts_Type = Counter64
_CvsVSLTxRrpEobcPkts_Object = MibTableColumn
cvsVSLTxRrpEobcPkts = _CvsVSLTxRrpEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 21),
    _CvsVSLTxRrpEobcPkts_Type()
)
cvsVSLTxRrpEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxRrpEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxRrpEobcPkts.setDescription("The number of transmitted RRP EOBC packets.")
_CvsVSLTxPingEobcPkts_Type = Counter64
_CvsVSLTxPingEobcPkts_Object = MibTableColumn
cvsVSLTxPingEobcPkts = _CvsVSLTxPingEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 22),
    _CvsVSLTxPingEobcPkts_Type()
)
cvsVSLTxPingEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxPingEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxPingEobcPkts.setDescription("The number of transmitted VSL PING EOBC packets.")
_CvsVSLTxProtoEobcPkts_Type = Counter64
_CvsVSLTxProtoEobcPkts_Object = MibTableColumn
cvsVSLTxProtoEobcPkts = _CvsVSLTxProtoEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 23),
    _CvsVSLTxProtoEobcPkts_Type()
)
cvsVSLTxProtoEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxProtoEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxProtoEobcPkts.setDescription("The number of transmitted ISSU's protocol EOBC packets.")
_CvsVSLTxDataEobcPkts_Type = Counter64
_CvsVSLTxDataEobcPkts_Object = MibTableColumn
cvsVSLTxDataEobcPkts = _CvsVSLTxDataEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 24),
    _CvsVSLTxDataEobcPkts_Type()
)
cvsVSLTxDataEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxDataEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxDataEobcPkts.setDescription("The number of transmitted ISSU's data EOBC packets.")
_CvsVSLTxAckEobcPkts_Type = Counter64
_CvsVSLTxAckEobcPkts_Object = MibTableColumn
cvsVSLTxAckEobcPkts = _CvsVSLTxAckEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 25),
    _CvsVSLTxAckEobcPkts_Type()
)
cvsVSLTxAckEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxAckEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxAckEobcPkts.setDescription("The number of transmitted ACK EOBC packets.")
_CvsVSLRxTotalEobcPkts_Type = Counter64
_CvsVSLRxTotalEobcPkts_Object = MibTableColumn
cvsVSLRxTotalEobcPkts = _CvsVSLRxTotalEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 26),
    _CvsVSLRxTotalEobcPkts_Type()
)
cvsVSLRxTotalEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxTotalEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxTotalEobcPkts.setDescription("The total number of received EOBC packets.")
_CvsVSLRxLmpEobcPkts_Type = Counter64
_CvsVSLRxLmpEobcPkts_Object = MibTableColumn
cvsVSLRxLmpEobcPkts = _CvsVSLRxLmpEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 27),
    _CvsVSLRxLmpEobcPkts_Type()
)
cvsVSLRxLmpEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxLmpEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxLmpEobcPkts.setDescription("The number of received LMP EOBC packets.")
_CvsVSLRxRrpEobcPkts_Type = Counter64
_CvsVSLRxRrpEobcPkts_Object = MibTableColumn
cvsVSLRxRrpEobcPkts = _CvsVSLRxRrpEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 28),
    _CvsVSLRxRrpEobcPkts_Type()
)
cvsVSLRxRrpEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxRrpEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxRrpEobcPkts.setDescription("The number of received RRP EOBC packets.")
_CvsVSLRxPingEobcPkts_Type = Counter64
_CvsVSLRxPingEobcPkts_Object = MibTableColumn
cvsVSLRxPingEobcPkts = _CvsVSLRxPingEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 29),
    _CvsVSLRxPingEobcPkts_Type()
)
cvsVSLRxPingEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxPingEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxPingEobcPkts.setDescription("The number of received VSL PING EOBC packets.")
_CvsVSLRxProtoEobcPkts_Type = Counter64
_CvsVSLRxProtoEobcPkts_Object = MibTableColumn
cvsVSLRxProtoEobcPkts = _CvsVSLRxProtoEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 30),
    _CvsVSLRxProtoEobcPkts_Type()
)
cvsVSLRxProtoEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxProtoEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxProtoEobcPkts.setDescription("The number of received ISSU's protocol EOBC packets.")
_CvsVSLRxDataEobcPkts_Type = Counter64
_CvsVSLRxDataEobcPkts_Object = MibTableColumn
cvsVSLRxDataEobcPkts = _CvsVSLRxDataEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 31),
    _CvsVSLRxDataEobcPkts_Type()
)
cvsVSLRxDataEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxDataEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxDataEobcPkts.setDescription("The number of received ISSU's data EOBC packets.")
_CvsVSLRxAckEobcPkts_Type = Counter64
_CvsVSLRxAckEobcPkts_Object = MibTableColumn
cvsVSLRxAckEobcPkts = _CvsVSLRxAckEobcPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 32),
    _CvsVSLRxAckEobcPkts_Type()
)
cvsVSLRxAckEobcPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxAckEobcPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxAckEobcPkts.setDescription("The number of received ACK EOBC packets.")
_CvsVSLTxTotalHCPkts_Type = Counter64
_CvsVSLTxTotalHCPkts_Object = MibTableColumn
cvsVSLTxTotalHCPkts = _CvsVSLTxTotalHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 33),
    _CvsVSLTxTotalHCPkts_Type()
)
cvsVSLTxTotalHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxTotalHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxTotalHCPkts.setDescription("The high capacity counter for the total number of transmitted packets.")
_CvsVSLTxErrorHCPkts_Type = Counter64
_CvsVSLTxErrorHCPkts_Object = MibTableColumn
cvsVSLTxErrorHCPkts = _CvsVSLTxErrorHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 34),
    _CvsVSLTxErrorHCPkts_Type()
)
cvsVSLTxErrorHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxErrorHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxErrorHCPkts.setDescription("The high capacity counter for the total number of transmitted error packets.")
_CvsVSLTxChksumErrHCPkts_Type = Counter64
_CvsVSLTxChksumErrHCPkts_Object = MibTableColumn
cvsVSLTxChksumErrHCPkts = _CvsVSLTxChksumErrHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 35),
    _CvsVSLTxChksumErrHCPkts_Type()
)
cvsVSLTxChksumErrHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLTxChksumErrHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLTxChksumErrHCPkts.setDescription("The high capacity counter for the number of transmitted packets with checksum error.")
_CvsVSLRxTotalHCPkts_Type = Counter64
_CvsVSLRxTotalHCPkts_Object = MibTableColumn
cvsVSLRxTotalHCPkts = _CvsVSLRxTotalHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 36),
    _CvsVSLRxTotalHCPkts_Type()
)
cvsVSLRxTotalHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxTotalHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxTotalHCPkts.setDescription("The high capacity counter for the total number of received packets.")
_CvsVSLRxErrorHCPkts_Type = Counter64
_CvsVSLRxErrorHCPkts_Object = MibTableColumn
cvsVSLRxErrorHCPkts = _CvsVSLRxErrorHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 37),
    _CvsVSLRxErrorHCPkts_Type()
)
cvsVSLRxErrorHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxErrorHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxErrorHCPkts.setDescription("The high capacity counter for the number of received error packets.")
_CvsVSLRxChksumErrHCPkts_Type = Counter64
_CvsVSLRxChksumErrHCPkts_Object = MibTableColumn
cvsVSLRxChksumErrHCPkts = _CvsVSLRxChksumErrHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 2, 1, 38),
    _CvsVSLRxChksumErrHCPkts_Type()
)
cvsVSLRxChksumErrHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLRxChksumErrHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLRxChksumErrHCPkts.setDescription("The high capacity counter for the number of received received packets with checksum error.")
_CvsVSLPortStatsTable_Object = MibTable
cvsVSLPortStatsTable = _CvsVSLPortStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cvsVSLPortStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortStatsTable.setDescription("This table contains the statistics information for the configured physical ports of the VSL (Virtual Switch Link) connection in the active core switch.")
_CvsVSLPortStatsEntry_Object = MibTableRow
cvsVSLPortStatsEntry = _CvsVSLPortStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1)
)
cvsVSLPortStatsEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLChannelIfindex"),
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortStatsIfindex"),
)
if mibBuilder.loadTexts:
    cvsVSLPortStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortStatsEntry.setDescription("The entry contains transmitting and receiving statistics information for a configured physical port of the VSL channel interface in the active core switch.")
_CvsVSLPortStatsIfindex_Type = InterfaceIndex
_CvsVSLPortStatsIfindex_Object = MibTableColumn
cvsVSLPortStatsIfindex = _CvsVSLPortStatsIfindex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 1),
    _CvsVSLPortStatsIfindex_Type()
)
cvsVSLPortStatsIfindex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvsVSLPortStatsIfindex.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortStatsIfindex.setDescription("The interface index for the configured physical port in the VSL.")
_CvsVSLPortTxOkPkts_Type = Counter32
_CvsVSLPortTxOkPkts_Object = MibTableColumn
cvsVSLPortTxOkPkts = _CvsVSLPortTxOkPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 2),
    _CvsVSLPortTxOkPkts_Type()
)
cvsVSLPortTxOkPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortTxOkPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortTxOkPkts.setDescription("The number of transmitted packets without errors for the port.")
_CvsVSLPortTxFailPkts_Type = Counter32
_CvsVSLPortTxFailPkts_Object = MibTableColumn
cvsVSLPortTxFailPkts = _CvsVSLPortTxFailPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 3),
    _CvsVSLPortTxFailPkts_Type()
)
cvsVSLPortTxFailPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortTxFailPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortTxFailPkts.setDescription("The number of transmitted packets that had local sending failures, such as out of buffers and other internal errors for the port.")
_CvsVSLPortRxBidirPkts_Type = Counter32
_CvsVSLPortRxBidirPkts_Object = MibTableColumn
cvsVSLPortRxBidirPkts = _CvsVSLPortRxBidirPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 4),
    _CvsVSLPortRxBidirPkts_Type()
)
cvsVSLPortRxBidirPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxBidirPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxBidirPkts.setDescription("The number of received packets indicating a bidirectional link for the port.")
_CvsVSLPortRxUnidirPkts_Type = Counter32
_CvsVSLPortRxUnidirPkts_Object = MibTableColumn
cvsVSLPortRxUnidirPkts = _CvsVSLPortRxUnidirPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 5),
    _CvsVSLPortRxUnidirPkts_Type()
)
cvsVSLPortRxUnidirPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxUnidirPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxUnidirPkts.setDescription("The number of received packets that do not indicate a bidirectional link for the port.")
_CvsVSLPortRxFailPkts_Type = Counter32
_CvsVSLPortRxFailPkts_Object = MibTableColumn
cvsVSLPortRxFailPkts = _CvsVSLPortRxFailPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 6),
    _CvsVSLPortRxFailPkts_Type()
)
cvsVSLPortRxFailPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxFailPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxFailPkts.setDescription("The number of received packets with incorrect data for the port.")
_CvsVSLPortRxBadPkts_Type = Counter32
_CvsVSLPortRxBadPkts_Object = MibTableColumn
cvsVSLPortRxBadPkts = _CvsVSLPortRxBadPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 7),
    _CvsVSLPortRxBadPkts_Type()
)
cvsVSLPortRxBadPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxBadPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxBadPkts.setDescription("The number of received packets with in invalid states for the port.")
_CvsVSLPortRxMyInfoMismatchPkts_Type = Counter32
_CvsVSLPortRxMyInfoMismatchPkts_Object = MibTableColumn
cvsVSLPortRxMyInfoMismatchPkts = _CvsVSLPortRxMyInfoMismatchPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 8),
    _CvsVSLPortRxMyInfoMismatchPkts_Type()
)
cvsVSLPortRxMyInfoMismatchPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxMyInfoMismatchPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxMyInfoMismatchPkts.setDescription("The number of received packets with mismatched local switch information for the port.")
_CvsVSLPortRxMyInfoAbsentPkts_Type = Counter32
_CvsVSLPortRxMyInfoAbsentPkts_Object = MibTableColumn
cvsVSLPortRxMyInfoAbsentPkts = _CvsVSLPortRxMyInfoAbsentPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 9),
    _CvsVSLPortRxMyInfoAbsentPkts_Type()
)
cvsVSLPortRxMyInfoAbsentPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxMyInfoAbsentPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxMyInfoAbsentPkts.setDescription("The number of received packets without local switch information for the port.")
_CvsVSLPortRxBadMacAddressPkts_Type = Counter32
_CvsVSLPortRxBadMacAddressPkts_Object = MibTableColumn
cvsVSLPortRxBadMacAddressPkts = _CvsVSLPortRxBadMacAddressPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 10),
    _CvsVSLPortRxBadMacAddressPkts_Type()
)
cvsVSLPortRxBadMacAddressPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxBadMacAddressPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxBadMacAddressPkts.setDescription("The number of received packets with bad MAC addresses information for the port.")
_CvsVSLPortRxBadSwitchIdPkts_Type = Counter32
_CvsVSLPortRxBadSwitchIdPkts_Object = MibTableColumn
cvsVSLPortRxBadSwitchIdPkts = _CvsVSLPortRxBadSwitchIdPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 11),
    _CvsVSLPortRxBadSwitchIdPkts_Type()
)
cvsVSLPortRxBadSwitchIdPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxBadSwitchIdPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxBadSwitchIdPkts.setDescription("The number of received packets with bad switch IDs information for the port.")
_CvsVSLPortRxDomainIdMismatchPkts_Type = Counter32
_CvsVSLPortRxDomainIdMismatchPkts_Object = MibTableColumn
cvsVSLPortRxDomainIdMismatchPkts = _CvsVSLPortRxDomainIdMismatchPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 12),
    _CvsVSLPortRxDomainIdMismatchPkts_Type()
)
cvsVSLPortRxDomainIdMismatchPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxDomainIdMismatchPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxDomainIdMismatchPkts.setDescription("The number of received packets with mismatched domain IDs information for the port.")
_CvsVSLPortRxPeerInfoMismatchPkts_Type = Counter32
_CvsVSLPortRxPeerInfoMismatchPkts_Object = MibTableColumn
cvsVSLPortRxPeerInfoMismatchPkts = _CvsVSLPortRxPeerInfoMismatchPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 3, 1, 13),
    _CvsVSLPortRxPeerInfoMismatchPkts_Type()
)
cvsVSLPortRxPeerInfoMismatchPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLPortRxPeerInfoMismatchPkts.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLPortRxPeerInfoMismatchPkts.setDescription("The number of received packets with mismatched peer information for the port.")
_CvsVSLLinkPortTable_Object = MibTable
cvsVSLLinkPortTable = _CvsVSLLinkPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cvsVSLLinkPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLLinkPortTable.setDescription("This table contains the information for the configured physical ports of the VSL (Virtual Switch Link) connections in the active core switch and standby switch.")
_CvsVSLLinkPortEntry_Object = MibTableRow
cvsVSLLinkPortEntry = _CvsVSLLinkPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 4, 1)
)
cvsVSLLinkPortEntry.setIndexNames(
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLChannelIfindex"),
    (0, "CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortStatsIfindex"),
)
if mibBuilder.loadTexts:
    cvsVSLLinkPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLLinkPortEntry.setDescription("The entry contains the information for the configured physical ports of the VSL (Virtual Switch Link) connections in the active core switch and standby switch.")
_CvsVSLLinkPeerInterface_Type = SnmpAdminString
_CvsVSLLinkPeerInterface_Object = MibTableColumn
cvsVSLLinkPeerInterface = _CvsVSLLinkPeerInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 3, 4, 1, 1),
    _CvsVSLLinkPeerInterface_Type()
)
cvsVSLLinkPeerInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsVSLLinkPeerInterface.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLLinkPeerInterface.setDescription("This object displays the interface name of the peer interface.")
_CvsModuleObjects_ObjectIdentity = ObjectIdentity
cvsModuleObjects = _CvsModuleObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4)
)
_CvsModuleTable_Object = MibTable
cvsModuleTable = _CvsModuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cvsModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleTable.setDescription("This table describes the information of the physical modules listed in the ENTITY-MIB entPhysicalTable, whose entPhysicalClass is module(9). This table only contains physical linecards, no sub-linecards or port level module entities.")
_CvsModuleEntry_Object = MibTableRow
cvsModuleEntry = _CvsModuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4, 1, 1)
)
cvsModuleEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cvsModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleEntry.setDescription("An entry describes the present physical module information.")
_CvsModuleVSSupported_Type = TruthValue
_CvsModuleVSSupported_Object = MibTableColumn
cvsModuleVSSupported = _CvsModuleVSSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4, 1, 1, 1),
    _CvsModuleVSSupported_Type()
)
cvsModuleVSSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsModuleVSSupported.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleVSSupported.setDescription("The physical module is supported in the virtual switch architecture or not.")
_CvsModuleVSLCapable_Type = TruthValue
_CvsModuleVSLCapable_Object = MibTableColumn
cvsModuleVSLCapable = _CvsModuleVSLCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4, 1, 1, 2),
    _CvsModuleVSLCapable_Type()
)
cvsModuleVSLCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsModuleVSLCapable.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleVSLCapable.setDescription("The physical module has the capability to build the VSL connection between 2 core switches in the virtual switch architecture or not. If any physical port in this physical module is with the capability to build the VSL connection, it means this module is VSL capable.")
_CvsModuleSlotNumber_Type = Unsigned32
_CvsModuleSlotNumber_Object = MibTableColumn
cvsModuleSlotNumber = _CvsModuleSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4, 1, 1, 3),
    _CvsModuleSlotNumber_Type()
)
cvsModuleSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsModuleSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleSlotNumber.setDescription("The module slot number for this physical module. If it is in the virtual switch environment, this object returns virtual slot number. If it is in the standalone environment, this object returns physical slot number.")


class _CvsModuleRprWarm_Type(Integer32):
    """Custom type cvsModuleRprWarm based on Integer32"""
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
          ("rprWarm", 2),
          ("cSSO", 3))
    )


_CvsModuleRprWarm_Type.__name__ = "Integer32"
_CvsModuleRprWarm_Object = MibTableColumn
cvsModuleRprWarm = _CvsModuleRprWarm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 4, 1, 1, 4),
    _CvsModuleRprWarm_Type()
)
cvsModuleRprWarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvsModuleRprWarm.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleRprWarm.setDescription("The object indicates in-chassis standby supervisor module's redundancy state in a VS environment. 'notApplicable' : the module is not applicable for the rest of states. 'rprWarm' : the module is the in-chassis standby supervisor in rpr warm state running as a DFC (Distributed Forwarding Card). 'cSSO' : the module is the in-chassis hot standby supervisor")
_CvsDualActiveDetection_ObjectIdentity = ObjectIdentity
cvsDualActiveDetection = _CvsDualActiveDetection_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 5)
)
_CvsDualActiveDetectionNotifEnable_Type = TruthValue
_CvsDualActiveDetectionNotifEnable_Object = MibScalar
cvsDualActiveDetectionNotifEnable = _CvsDualActiveDetectionNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 5, 1),
    _CvsDualActiveDetectionNotifEnable_Type()
)
cvsDualActiveDetectionNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifEnable.setDescription("Enable or disable the generation of cvsDualActiveDetectionNotif notification.")
_CvsDualActiveDetectionInformation_Type = SnmpAdminString
_CvsDualActiveDetectionInformation_Object = MibScalar
cvsDualActiveDetectionInformation = _CvsDualActiveDetectionInformation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 1, 5, 2),
    _CvsDualActiveDetectionInformation_Type()
)
cvsDualActiveDetectionInformation.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvsDualActiveDetectionInformation.setStatus("current")
if mibBuilder.loadTexts:
    cvsDualActiveDetectionInformation.setDescription("This object provides information about the dual active notification cvsDualActiveDetectionNotif, i.e., the cause of dual-active, the detection method.")
_CiscoVirtualSwitchMIBConform_ObjectIdentity = ObjectIdentity
ciscoVirtualSwitchMIBConform = _CiscoVirtualSwitchMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2)
)
_CvsMIBCompliances_ObjectIdentity = ObjectIdentity
cvsMIBCompliances = _CvsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 1)
)
_CvsMIBGroups_ObjectIdentity = ObjectIdentity
cvsMIBGroups = _CvsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2)
)

# Managed Objects groups

cvsGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 1)
)
cvsGlobalGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsDomain"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsSwitchID"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsSwitchCapability"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsSwitchMode"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsSwitchConvertingStatus"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLChangeNotifEnable"))
)
if mibBuilder.loadTexts:
    cvsGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsGlobalGroup.setDescription("The collection of objects which are used in the virtual switch or standalone environment.")

cvsCoreSwitchGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 2)
)
cvsCoreSwitchGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchPriority"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchPreempt"))
)
if mibBuilder.loadTexts:
    cvsCoreSwitchGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchGroup.setDescription("The collection of objects which are used to configure the selection information of the active or standby core switches in the virtual switch environment.")

cvsChassisGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 3)
)
cvsChassisGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisSwitchID"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisRole"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisUpTime"))
)
if mibBuilder.loadTexts:
    cvsChassisGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsChassisGroup.setDescription("The collection of objects which are used to monitor the chassis information in virtual switch architecture.")

cvsVSLConnectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 4)
)
cvsVSLConnectionGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLCoreSwitchID"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectOperStatus"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLLastConnectionStateChange"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConfiguredPortCount"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLOperationalPortCount"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectionRowStatus"))
)
if mibBuilder.loadTexts:
    cvsVSLConnectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLConnectionGroup.setDescription("The collection of objects which are used to configure the VSL connection information in standalone or virtual switch environment.")

cvsVSLStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 5)
)
cvsVSLStatisticsGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxTotalPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxErrorPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxChksumErrPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxTotalPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxErrorPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxChksumErrPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortTxOkPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortTxFailPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxBidirPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxUnidirPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxFailPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxBadPkts"))
)
if mibBuilder.loadTexts:
    cvsVSLStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLStatisticsGroup.setDescription("The collection of objects which are used to monitor the VSL statistics information in virtual switch architecture.")

cvsModuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 6)
)
cvsModuleGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleVSSupported"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleVSLCapable"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleSlotNumber"))
)
if mibBuilder.loadTexts:
    cvsModuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsModuleGroup.setDescription("The collection of objects which are used to monitor the physical module information.")

cvsVSLStatisticsExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 8)
)
cvsVSLStatisticsExtGroup.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxLmpPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxRrpPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxPingPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxProtoPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxDataPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxAckPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxLmpPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxRrpPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxPingPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxProtoPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxDataPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxAckPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxTotalEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxLmpEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxRrpEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxPingEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxProtoEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxDataEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxAckEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxTotalEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxLmpEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxRrpEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxPingEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxProtoEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxDataEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxAckEobcPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxTotalHCPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxErrorHCPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLTxChksumErrHCPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxTotalHCPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxErrorHCPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLRxChksumErrHCPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxMyInfoMismatchPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxMyInfoAbsentPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxBadMacAddressPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxBadSwitchIdPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxDomainIdMismatchPkts"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLPortRxPeerInfoMismatchPkts"))
)
if mibBuilder.loadTexts:
    cvsVSLStatisticsExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLStatisticsExtGroup.setDescription("The collection of objects which are used to monitor the more detail VSL statistics information in virtual switch architecture.")

cvsVssModuleStandbyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 9)
)
cvsVssModuleStandbyGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleRprWarm")
)
if mibBuilder.loadTexts:
    cvsVssModuleStandbyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsVssModuleStandbyGroup.setDescription("The collection of objects which are used to monitor the module in-chassis standby status information.")

cvsCoreSwitchLocationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 10)
)
cvsCoreSwitchLocationGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchLocation")
)
if mibBuilder.loadTexts:
    cvsCoreSwitchLocationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsCoreSwitchLocationGroup.setDescription("The collection of objects which are used to configure the location information of the core switches in the virtual switch environment.")

cvsDualActiveDetectionNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 11)
)
cvsDualActiveDetectionNotifsControlGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifEnable")
)
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifsControlGroup.setDescription("The collection of object(s) which are used to control the notification of dual active detection in the virtual switch environment.")

cvsDualActiveDetectionNotifsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 12)
)
cvsDualActiveDetectionNotifsInfoGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionInformation")
)
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifsInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifsInfoGroup.setDescription("The collection of object(s) providing variable binding for the dual active detection notification in the virtual switch environment.")

cvsVSLLinkPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 14)
)
cvsVSLLinkPortGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLLinkPeerInterface")
)
if mibBuilder.loadTexts:
    cvsVSLLinkPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvsVSLLinkPortGroup.setDescription("The collection of object(s) which are used to get the VSL Interface Name.")


# Notification objects

cvsVSLConnectionChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 0, 1)
)
cvsVSLConnectionChangeNotif.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectOperStatus")
)
if mibBuilder.loadTexts:
    cvsVSLConnectionChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvsVSLConnectionChangeNotif.setDescription("The notification will be generated when the state of the VSL connection is changed.")

cvsDualActiveDetectionNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 0, 2)
)
cvsDualActiveDetectionNotif.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsSwitchID"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionInformation"))
)
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotif.setDescription("The notification will be generated when dual-active is detected.")


# Notifications groups

cvsConnectionNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 7)
)
cvsConnectionNotifsGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectionChangeNotif")
)
if mibBuilder.loadTexts:
    cvsConnectionNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvsConnectionNotifsGroup.setDescription("The collection of notifications for the connections in virtual switch environment.")

cvsDualActiveDetectionNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 2, 13)
)
cvsDualActiveDetectionNotifsGroup.setObjects(
    ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotif")
)
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvsDualActiveDetectionNotifsGroup.setDescription("The collection of notification(s) for the dual active detection in the virtual switch environment.")


# Agent capabilities


# Module compliance

cvsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 1, 1)
)
cvsMIBCompliance.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsGlobalGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectionGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsConnectionNotifsGroup"))
)
if mibBuilder.loadTexts:
    cvsMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvsMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-VIRTUAL-SWITCH-MIB.")

cvsMIBComplianceV02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 1, 2)
)
cvsMIBComplianceV02.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsGlobalGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVssModuleStandbyGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectionGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsConnectionNotifsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsExtGroup"))
)
if mibBuilder.loadTexts:
    cvsMIBComplianceV02.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvsMIBComplianceV02.setDescription("The compliance statement for entities which implement the CISCO-VIRTUAL-SWITCH-MIB.")

cvsMIBComplianceV03 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 1, 3)
)
cvsMIBComplianceV03.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsGlobalGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVssModuleStandbyGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectionGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsConnectionNotifsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsExtGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchLocationGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifsControlGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifsInfoGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifsGroup"))
)
if mibBuilder.loadTexts:
    cvsMIBComplianceV03.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvsMIBComplianceV03.setDescription("The compliance statement for entities which implement the CISCO-VIRTUAL-SWITCH-MIB.")

cvsMIBComplianceV04 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 388, 2, 1, 4)
)
cvsMIBComplianceV04.setObjects(
      *(("CISCO-VIRTUAL-SWITCH-MIB", "cvsGlobalGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsModuleGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVssModuleStandbyGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsChassisGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLConnectionGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsConnectionNotifsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLStatisticsExtGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsCoreSwitchLocationGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifsControlGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifsInfoGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsDualActiveDetectionNotifsGroup"),
        ("CISCO-VIRTUAL-SWITCH-MIB", "cvsVSLLinkPortGroup"))
)
if mibBuilder.loadTexts:
    cvsMIBComplianceV04.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvsMIBComplianceV04.setDescription("The compliance statement for entities which implement the CISCO-VIRTUAL-SWITCH-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VIRTUAL-SWITCH-MIB",
    **{"VSSwitchID": VSSwitchID,
       "VSSwitchCapability": VSSwitchCapability,
       "VSSwitchMode": VSSwitchMode,
       "VSSwitchRole": VSSwitchRole,
       "VSConnectStatus": VSConnectStatus,
       "ciscoVirtualSwitchMIB": ciscoVirtualSwitchMIB,
       "ciscoVirtualSwitchMIBNotifs": ciscoVirtualSwitchMIBNotifs,
       "cvsVSLConnectionChangeNotif": cvsVSLConnectionChangeNotif,
       "cvsDualActiveDetectionNotif": cvsDualActiveDetectionNotif,
       "ciscoVirtualSwitchMIBObjects": ciscoVirtualSwitchMIBObjects,
       "cvsGlobalObjects": cvsGlobalObjects,
       "cvsDomain": cvsDomain,
       "cvsSwitchID": cvsSwitchID,
       "cvsSwitchCapability": cvsSwitchCapability,
       "cvsSwitchMode": cvsSwitchMode,
       "cvsSwitchConvertingStatus": cvsSwitchConvertingStatus,
       "cvsVSLChangeNotifEnable": cvsVSLChangeNotifEnable,
       "cvsChassisObjects": cvsChassisObjects,
       "cvsCoreSwitchConfigTable": cvsCoreSwitchConfigTable,
       "cvsCoreSwitchConfigEntry": cvsCoreSwitchConfigEntry,
       "cvsCoreSwitchID": cvsCoreSwitchID,
       "cvsCoreSwitchPriority": cvsCoreSwitchPriority,
       "cvsCoreSwitchPreempt": cvsCoreSwitchPreempt,
       "cvsCoreSwitchLocation": cvsCoreSwitchLocation,
       "cvsChassisTable": cvsChassisTable,
       "cvsChassisEntry": cvsChassisEntry,
       "cvsChassisSwitchID": cvsChassisSwitchID,
       "cvsChassisRole": cvsChassisRole,
       "cvsChassisUpTime": cvsChassisUpTime,
       "cvsVSLObjects": cvsVSLObjects,
       "cvsVSLConnectionTable": cvsVSLConnectionTable,
       "cvsVSLConnectionEntry": cvsVSLConnectionEntry,
       "cvsVSLChannelIfindex": cvsVSLChannelIfindex,
       "cvsVSLCoreSwitchID": cvsVSLCoreSwitchID,
       "cvsVSLConnectOperStatus": cvsVSLConnectOperStatus,
       "cvsVSLLastConnectionStateChange": cvsVSLLastConnectionStateChange,
       "cvsVSLConfiguredPortCount": cvsVSLConfiguredPortCount,
       "cvsVSLOperationalPortCount": cvsVSLOperationalPortCount,
       "cvsVSLConnectionRowStatus": cvsVSLConnectionRowStatus,
       "cvsVSLStatsTable": cvsVSLStatsTable,
       "cvsVSLStatsEntry": cvsVSLStatsEntry,
       "cvsVSLTxTotalPkts": cvsVSLTxTotalPkts,
       "cvsVSLTxErrorPkts": cvsVSLTxErrorPkts,
       "cvsVSLTxChksumErrPkts": cvsVSLTxChksumErrPkts,
       "cvsVSLRxTotalPkts": cvsVSLRxTotalPkts,
       "cvsVSLRxErrorPkts": cvsVSLRxErrorPkts,
       "cvsVSLRxChksumErrPkts": cvsVSLRxChksumErrPkts,
       "cvsVSLTxLmpPkts": cvsVSLTxLmpPkts,
       "cvsVSLTxRrpPkts": cvsVSLTxRrpPkts,
       "cvsVSLTxPingPkts": cvsVSLTxPingPkts,
       "cvsVSLTxProtoPkts": cvsVSLTxProtoPkts,
       "cvsVSLTxDataPkts": cvsVSLTxDataPkts,
       "cvsVSLTxAckPkts": cvsVSLTxAckPkts,
       "cvsVSLRxLmpPkts": cvsVSLRxLmpPkts,
       "cvsVSLRxRrpPkts": cvsVSLRxRrpPkts,
       "cvsVSLRxPingPkts": cvsVSLRxPingPkts,
       "cvsVSLRxProtoPkts": cvsVSLRxProtoPkts,
       "cvsVSLRxDataPkts": cvsVSLRxDataPkts,
       "cvsVSLRxAckPkts": cvsVSLRxAckPkts,
       "cvsVSLTxTotalEobcPkts": cvsVSLTxTotalEobcPkts,
       "cvsVSLTxLmpEobcPkts": cvsVSLTxLmpEobcPkts,
       "cvsVSLTxRrpEobcPkts": cvsVSLTxRrpEobcPkts,
       "cvsVSLTxPingEobcPkts": cvsVSLTxPingEobcPkts,
       "cvsVSLTxProtoEobcPkts": cvsVSLTxProtoEobcPkts,
       "cvsVSLTxDataEobcPkts": cvsVSLTxDataEobcPkts,
       "cvsVSLTxAckEobcPkts": cvsVSLTxAckEobcPkts,
       "cvsVSLRxTotalEobcPkts": cvsVSLRxTotalEobcPkts,
       "cvsVSLRxLmpEobcPkts": cvsVSLRxLmpEobcPkts,
       "cvsVSLRxRrpEobcPkts": cvsVSLRxRrpEobcPkts,
       "cvsVSLRxPingEobcPkts": cvsVSLRxPingEobcPkts,
       "cvsVSLRxProtoEobcPkts": cvsVSLRxProtoEobcPkts,
       "cvsVSLRxDataEobcPkts": cvsVSLRxDataEobcPkts,
       "cvsVSLRxAckEobcPkts": cvsVSLRxAckEobcPkts,
       "cvsVSLTxTotalHCPkts": cvsVSLTxTotalHCPkts,
       "cvsVSLTxErrorHCPkts": cvsVSLTxErrorHCPkts,
       "cvsVSLTxChksumErrHCPkts": cvsVSLTxChksumErrHCPkts,
       "cvsVSLRxTotalHCPkts": cvsVSLRxTotalHCPkts,
       "cvsVSLRxErrorHCPkts": cvsVSLRxErrorHCPkts,
       "cvsVSLRxChksumErrHCPkts": cvsVSLRxChksumErrHCPkts,
       "cvsVSLPortStatsTable": cvsVSLPortStatsTable,
       "cvsVSLPortStatsEntry": cvsVSLPortStatsEntry,
       "cvsVSLPortStatsIfindex": cvsVSLPortStatsIfindex,
       "cvsVSLPortTxOkPkts": cvsVSLPortTxOkPkts,
       "cvsVSLPortTxFailPkts": cvsVSLPortTxFailPkts,
       "cvsVSLPortRxBidirPkts": cvsVSLPortRxBidirPkts,
       "cvsVSLPortRxUnidirPkts": cvsVSLPortRxUnidirPkts,
       "cvsVSLPortRxFailPkts": cvsVSLPortRxFailPkts,
       "cvsVSLPortRxBadPkts": cvsVSLPortRxBadPkts,
       "cvsVSLPortRxMyInfoMismatchPkts": cvsVSLPortRxMyInfoMismatchPkts,
       "cvsVSLPortRxMyInfoAbsentPkts": cvsVSLPortRxMyInfoAbsentPkts,
       "cvsVSLPortRxBadMacAddressPkts": cvsVSLPortRxBadMacAddressPkts,
       "cvsVSLPortRxBadSwitchIdPkts": cvsVSLPortRxBadSwitchIdPkts,
       "cvsVSLPortRxDomainIdMismatchPkts": cvsVSLPortRxDomainIdMismatchPkts,
       "cvsVSLPortRxPeerInfoMismatchPkts": cvsVSLPortRxPeerInfoMismatchPkts,
       "cvsVSLLinkPortTable": cvsVSLLinkPortTable,
       "cvsVSLLinkPortEntry": cvsVSLLinkPortEntry,
       "cvsVSLLinkPeerInterface": cvsVSLLinkPeerInterface,
       "cvsModuleObjects": cvsModuleObjects,
       "cvsModuleTable": cvsModuleTable,
       "cvsModuleEntry": cvsModuleEntry,
       "cvsModuleVSSupported": cvsModuleVSSupported,
       "cvsModuleVSLCapable": cvsModuleVSLCapable,
       "cvsModuleSlotNumber": cvsModuleSlotNumber,
       "cvsModuleRprWarm": cvsModuleRprWarm,
       "cvsDualActiveDetection": cvsDualActiveDetection,
       "cvsDualActiveDetectionNotifEnable": cvsDualActiveDetectionNotifEnable,
       "cvsDualActiveDetectionInformation": cvsDualActiveDetectionInformation,
       "ciscoVirtualSwitchMIBConform": ciscoVirtualSwitchMIBConform,
       "cvsMIBCompliances": cvsMIBCompliances,
       "cvsMIBCompliance": cvsMIBCompliance,
       "cvsMIBComplianceV02": cvsMIBComplianceV02,
       "cvsMIBComplianceV03": cvsMIBComplianceV03,
       "cvsMIBComplianceV04": cvsMIBComplianceV04,
       "cvsMIBGroups": cvsMIBGroups,
       "cvsGlobalGroup": cvsGlobalGroup,
       "cvsCoreSwitchGroup": cvsCoreSwitchGroup,
       "cvsChassisGroup": cvsChassisGroup,
       "cvsVSLConnectionGroup": cvsVSLConnectionGroup,
       "cvsVSLStatisticsGroup": cvsVSLStatisticsGroup,
       "cvsModuleGroup": cvsModuleGroup,
       "cvsConnectionNotifsGroup": cvsConnectionNotifsGroup,
       "cvsVSLStatisticsExtGroup": cvsVSLStatisticsExtGroup,
       "cvsVssModuleStandbyGroup": cvsVssModuleStandbyGroup,
       "cvsCoreSwitchLocationGroup": cvsCoreSwitchLocationGroup,
       "cvsDualActiveDetectionNotifsControlGroup": cvsDualActiveDetectionNotifsControlGroup,
       "cvsDualActiveDetectionNotifsInfoGroup": cvsDualActiveDetectionNotifsInfoGroup,
       "cvsDualActiveDetectionNotifsGroup": cvsDualActiveDetectionNotifsGroup,
       "cvsVSLLinkPortGroup": cvsVSLLinkPortGroup}
)
