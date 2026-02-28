# SNMP MIB module (CISCO-VSIMASTER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VSIMASTER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:42 2026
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

ciscoVsiMasterMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 162)
)
if mibBuilder.loadTexts:
    ciscoVsiMasterMIB.setRevisions(
        ("2000-10-17 00:00",
         "2000-06-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVsiMasterMIB.setLastUpdated("200010170000Z")
if mibBuilder.loadTexts:
    ciscoVsiMasterMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVsiMasterMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS e-mail: cs-snmp@cisco.com ")
if mibBuilder.loadTexts:
    ciscoVsiMasterMIB.setDescription("This MIB module contains objects related to the master side of the Virtual Switch Interface protocol used for control of ATM switches.")


# Types definitions


# TEXTUAL-CONVENTIONS



class VsiControllerIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the controller index for each Virtual Switch Interface (VSI) controller in the domain of the VSI Master. The value is an internally generated unique number with local significance only. It must remain constant after the VSI Master sub-system is initialized."


class VsiSessionIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines a unique value, greater than zero, for each VSI session in the managed system. The value should remain constant after a VSI session is reinitialized."


class VsiLogicalIfIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines a unique value, greater than zero, for each VSI logical interface controlled by the managed system. A logical interface index is an abstract number that is generated and provided by a Slave, and represents a virtual interface. It is used by the Master, when communicating with the Slave, to gain access to interface data, including ifIndex. This is not a selector index for ifType, ifName, ifOperState, and ifAdminState, etc."


class VsiXCIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines a unique value, greater than zero, for each cross-connect on a managed system controlled by VSI. The value should remain constant after a cross-connect is initialized, for the duration of the life of the cross-connect."


# MIB Managed Objects in the order of their OIDs

_CiscoVsiMasterObjects_ObjectIdentity = ObjectIdentity
ciscoVsiMasterObjects = _CiscoVsiMasterObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1)
)
_VsiMasterControllerTable_Object = MibTable
vsiMasterControllerTable = _VsiMasterControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1)
)
if mibBuilder.loadTexts:
    vsiMasterControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    vsiMasterControllerTable.setDescription("A table containing a set of VSI controllers. Each controller represents an instance of the VSI Master control protocol. A controller communicates with a set of VSI Slaves across a control interface. Running the VSI protocol, the controller supports a network control application. Through VSI, such an application can control the Virtual Circuit cross-connect table inside the ATM switch, perform monitoring and statistics collection of interfaces and virtual circuits on the switch, and discover configuration information from within the switch.")
_VsiMasterControllerEntry_Object = MibTableRow
vsiMasterControllerEntry = _VsiMasterControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1)
)
vsiMasterControllerEntry.setIndexNames(
    (0, "CISCO-VSIMASTER-MIB", "vsiControllerIndex"),
)
if mibBuilder.loadTexts:
    vsiMasterControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    vsiMasterControllerEntry.setDescription("An entry containing management information applicable to a controller which uses the VSI protocol. Controller entries represent internally generated control structures. Therefore each row is created by the agent in response to the learning of a controller's instantiation. Instantiation of a controller is performed by the VSI Master protocol implementation under management via this MIB. These structures, once instantiated, are never deleted. Each controller manages a set of VSI slaves, via a protocol instance called a Session.")
_VsiControllerIndex_Type = VsiControllerIndex
_VsiControllerIndex_Object = MibTableColumn
vsiControllerIndex = _VsiControllerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 1),
    _VsiControllerIndex_Type()
)
vsiControllerIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiControllerIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiControllerIndex.setDescription("A unique value per VSI controller, greater than 0. This object gets its value from the vsiControllerId, and is used for row selection within the vsiMasterControllerTable.")


class _VsiControllerId_Type(Integer32):
    """Custom type vsiControllerId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VsiControllerId_Type.__name__ = "Integer32"
_VsiControllerId_Object = MibTableColumn
vsiControllerId = _VsiControllerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 2),
    _VsiControllerId_Type()
)
vsiControllerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiControllerId.setStatus("current")
if mibBuilder.loadTexts:
    vsiControllerId.setDescription("The controller identifier for the VSI controller. Values are arbitrarily assigned by the VSI protocol implementation being managed via this MIB, with local significance only. These values appear in the header of all VSI protocol messages.")


class _VsiCrossConnects_Type(Integer32):
    """Custom type vsiCrossConnects based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VsiCrossConnects_Type.__name__ = "Integer32"
_VsiCrossConnects_Object = MibTableColumn
vsiCrossConnects = _VsiCrossConnects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 3),
    _VsiCrossConnects_Type()
)
vsiCrossConnects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiCrossConnects.setStatus("current")
if mibBuilder.loadTexts:
    vsiCrossConnects.setDescription("This object contains a value equal to the number of cross-connects being controlled via VSI protocol via this controller.")


class _VsiControllerType_Type(Integer32):
    """Custom type vsiControllerType based on Integer32"""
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
        *(("other", 1),
          ("mpls", 2),
          ("pnni", 3),
          ("par", 4))
    )


_VsiControllerType_Type.__name__ = "Integer32"
_VsiControllerType_Object = MibTableColumn
vsiControllerType = _VsiControllerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 4),
    _VsiControllerType_Type()
)
vsiControllerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiControllerType.setStatus("current")
if mibBuilder.loadTexts:
    vsiControllerType.setDescription("A VSI controller represents an instance of a service layer accessible to a network control application. This object serves to identify the type of the network control application currently being supported by this controller. other(1): the type is unspecified. mpls(2): indicates that the client is a Label Switch Controller performing Multi Protocol Label Switching. pnni(3): indicates that the client is an instance of the ATM Private Network to Network Interface. par(4): indicates that the client is an instance of ATM Portable Autoroute.")


class _VsiBaseVersionSupported_Type(Integer32):
    """Custom type vsiBaseVersionSupported based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VsiBaseVersionSupported_Type.__name__ = "Integer32"
_VsiBaseVersionSupported_Object = MibTableColumn
vsiBaseVersionSupported = _VsiBaseVersionSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 5),
    _VsiBaseVersionSupported_Type()
)
vsiBaseVersionSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiBaseVersionSupported.setStatus("current")
if mibBuilder.loadTexts:
    vsiBaseVersionSupported.setDescription("A VSI Master protocol instance defines internally a set of versions of the protocol that it will support. These versions are numbered, by default, starting from 1. This object makes available the lowest numbered version that the VSI Master protocol supports. This object is related to the other vsiMasterControllerEntry objects, vsiTopVersionSupported and vsiVersionInUse.")


class _VsiTopVersionSupported_Type(Integer32):
    """Custom type vsiTopVersionSupported based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VsiTopVersionSupported_Type.__name__ = "Integer32"
_VsiTopVersionSupported_Object = MibTableColumn
vsiTopVersionSupported = _VsiTopVersionSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 6),
    _VsiTopVersionSupported_Type()
)
vsiTopVersionSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiTopVersionSupported.setStatus("current")
if mibBuilder.loadTexts:
    vsiTopVersionSupported.setDescription("A VSI Master protocol instance defines internally a set of versions of the protocol that it will support. These versions are numbered, by default, starting from 1. This object makes available the highest numbered version that the VSI Master protocol supports. This object is related to the other vsiMasterControllerEntry objects, vsiBaseVersionSupported and vsiVersionInUse.")


class _VsiVersionInUse_Type(Integer32):
    """Custom type vsiVersionInUse based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VsiVersionInUse_Type.__name__ = "Integer32"
_VsiVersionInUse_Object = MibTableColumn
vsiVersionInUse = _VsiVersionInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 7),
    _VsiVersionInUse_Type()
)
vsiVersionInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiVersionInUse.setStatus("current")
if mibBuilder.loadTexts:
    vsiVersionInUse.setDescription("The number of the VSI version currently being used by this controller. Protocol selection procedures dictate that this should be the highest value of protocol version, between vsiBaseVersionSupported and vsiTopVersionSupported, that is supported by all slaves. An exception to this rule will occur when the version is constrained to a specific value indicated by the vsiSpecifiedVersion object.")


class _VsiSpecifiedVersion_Type(Integer32):
    """Custom type vsiSpecifiedVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VsiSpecifiedVersion_Type.__name__ = "Integer32"
_VsiSpecifiedVersion_Object = MibTableColumn
vsiSpecifiedVersion = _VsiSpecifiedVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 8),
    _VsiSpecifiedVersion_Type()
)
vsiSpecifiedVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiSpecifiedVersion.setStatus("current")
if mibBuilder.loadTexts:
    vsiSpecifiedVersion.setDescription("When this object is written with a non-zero value, re-synchronization procedures will be initiated, if necessary, in order to constrain the master and slaves to use the indicated protocol version. When written with zero (0), the master and slaves should use the version dictated by the usual protocol version selection procedures; resynchronization procedures will be invoked, if necessary, to achieve this result.")
_VsiControlInterface_Type = InterfaceIndex
_VsiControlInterface_Object = MibTableColumn
vsiControlInterface = _VsiControlInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 9),
    _VsiControlInterface_Type()
)
vsiControlInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiControlInterface.setStatus("current")
if mibBuilder.loadTexts:
    vsiControlInterface.setDescription("A VSI controller communicates with a set of VSI Slaves across a control interface. The controller is connected to the ATM switch via an ATM link called the Slave Control Link. The interface at the Master end of the link is the Master Control Port, and is described by this object; it is the ifIndex of this Master Control Port.")
_VsiLogicalControlInterface_Type = VsiLogicalIfIndex
_VsiLogicalControlInterface_Object = MibTableColumn
vsiLogicalControlInterface = _VsiLogicalControlInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 10),
    _VsiLogicalControlInterface_Type()
)
vsiLogicalControlInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalControlInterface.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalControlInterface.setDescription("This object describes the instance of a logical interface index bound to the slave end of the Slave Control Link, which is referred to in the description of vsiControlInterface.")
_VsiControlIfIpAddress_Type = IpAddress
_VsiControlIfIpAddress_Object = MibTableColumn
vsiControlIfIpAddress = _VsiControlIfIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 11),
    _VsiControlIfIpAddress_Type()
)
vsiControlIfIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiControlIfIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    vsiControlIfIpAddress.setDescription("The IP address of the interface identified by the associated vsiControlInterface object.")


class _VsiAvailableChnlWarnThreshold_Type(Integer32):
    """Custom type vsiAvailableChnlWarnThreshold based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VsiAvailableChnlWarnThreshold_Type.__name__ = "Integer32"
_VsiAvailableChnlWarnThreshold_Object = MibTableColumn
vsiAvailableChnlWarnThreshold = _VsiAvailableChnlWarnThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 12),
    _VsiAvailableChnlWarnThreshold_Type()
)
vsiAvailableChnlWarnThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiAvailableChnlWarnThreshold.setStatus("current")
if mibBuilder.loadTexts:
    vsiAvailableChnlWarnThreshold.setDescription("A controller has in its domain multiple instances of the vsiLogicalIfAvailIngressChnls and vsiLogicalIfAvailEgressChnls counters. This set of values, associated with all the logical interfaces in the vsiLogicalIfTable, is monitored so as to note the minimum value. The minimum observed value is compared against this threshold object. If the minimum observed value is less than this threshold, and the value at the last comparison was greater than or equal to this threshold, a single event will be generated, to indicate a warning that available channels are being depleted. After a warning event is generated, another such event will not be generated unless the vsiAvailableChnlAlarmThreshold is reached. If the vsiAvailableChnlAlarmThreshold is reached and then the minimum observed value is greater than or equal to this threshold, a single event is generated, to indicate that a recovery of resources has occurred. If this object contains the value zero, then the thresholding operation will be disabled. Otherwise, the value of this object must be greater than or equal to the value of the associated vsiAvailableChnlAlarmThreshold object. Notification emissions are also gated by the vsiXCTrapEnable object.")


class _VsiAvailableChnlAlarmThreshold_Type(Integer32):
    """Custom type vsiAvailableChnlAlarmThreshold based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VsiAvailableChnlAlarmThreshold_Type.__name__ = "Integer32"
_VsiAvailableChnlAlarmThreshold_Object = MibTableColumn
vsiAvailableChnlAlarmThreshold = _VsiAvailableChnlAlarmThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 13),
    _VsiAvailableChnlAlarmThreshold_Type()
)
vsiAvailableChnlAlarmThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiAvailableChnlAlarmThreshold.setStatus("current")
if mibBuilder.loadTexts:
    vsiAvailableChnlAlarmThreshold.setDescription("A controller has in its domain multiple instances of the vsiLogicalIfAvailIngressChnls and vsiLogicalIfAvailEgressChnls counters. This set of values, associated with all the logical interfaces in the vsiLogicalIfTable, is monitored so as to note the minimum value. The minimum observed value is compared against this threshold object. If the minimum observed value is less than this threshold, and the value at the last comparison was greater than or equal to this threshold, a single event will be generated, to indicate an alarm that available channels are being depleted. After an alarm event is generated, another such event will not be generated unless the vsiAvailableChnlWarnThreshold is reached. If this object contains the value zero, then the thresholding operation will be disabled. Otherwise, the value of this object must be less than or equal to the value of the associated vsiAvailableChnlWarnThreshold object. Notification emissions are also gated by the vsiXCTrapEnable object.")


class _VsiAvailableChnlThresholdStatus_Type(Integer32):
    """Custom type vsiAvailableChnlThresholdStatus based on Integer32"""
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
        *(("warning", 1),
          ("alarm", 2),
          ("recovery", 3),
          ("normal", 4))
    )


_VsiAvailableChnlThresholdStatus_Type.__name__ = "Integer32"
_VsiAvailableChnlThresholdStatus_Object = MibTableColumn
vsiAvailableChnlThresholdStatus = _VsiAvailableChnlThresholdStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 1, 1, 14),
    _VsiAvailableChnlThresholdStatus_Type()
)
vsiAvailableChnlThresholdStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiAvailableChnlThresholdStatus.setStatus("current")
if mibBuilder.loadTexts:
    vsiAvailableChnlThresholdStatus.setDescription("As described for the vsiAvailableChnlWarnThreshold and vsiAvailableChnlAlarmThreshold objects, events are generated when these thresholds are crossed. This object defines a set of unique values that are used with the vsiLcnExhaustionNotice to convey information about the context of a threshold crossing. warning(1): the event qualifier for indicating vsiAvailableChnlWarnThreshold violations. alarm(2): the event qualifier for indicating vsiAvailableChnlAlarmThreshold violations. recovery(3): the event qualifier for indicating vsiAvailableChnlWarnThreshold recovery. normal(4): the initial value that indicates that no thresholds have been crossed.")
_VsiSessionTable_Object = MibTable
vsiSessionTable = _VsiSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2)
)
if mibBuilder.loadTexts:
    vsiSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionTable.setDescription("A table containing VSI master-slave session status information. Each VSI controller manages a set of VSI slaves, via a protocol instance called a Session. VSI slaves are entities that reside on the controlled ATM switch. Their number and characteristics are discovered by the VSI controller via the VSI protocol. This table has an entry for each slave so discovered.")
_VsiSessionEntry_Object = MibTableRow
vsiSessionEntry = _VsiSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1)
)
vsiSessionEntry.setIndexNames(
    (0, "CISCO-VSIMASTER-MIB", "vsiSessionControllerIndex"),
    (0, "CISCO-VSIMASTER-MIB", "vsiSessionIndex"),
)
if mibBuilder.loadTexts:
    vsiSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionEntry.setDescription("A vsiSessionEntry is a set of objects that together represent the status of each instance of VSI protocol and the slave in an ATM switch to which that instance corresponds. There is one vsiSession for each slave. The number of slaves is discovered via the VSI protocol. Each slave is responsible for a subset of the total number of external interfaces on the ATM switch. Session entries refer back to their respective controllers via vsiSessionControllerIndex, and are in turn referred to by vsiLogicalIfSessionIndex in the VsiLogicalIfEntry. These entries are never deleted.")
_VsiSessionControllerIndex_Type = VsiControllerIndex
_VsiSessionControllerIndex_Object = MibTableColumn
vsiSessionControllerIndex = _VsiSessionControllerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 1),
    _VsiSessionControllerIndex_Type()
)
vsiSessionControllerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vsiSessionControllerIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionControllerIndex.setDescription("The ID of the controller which controls this master-slave session. This identifies which vsiMasterControllerEntry represents the controller communicating with a slave through this Session.")
_VsiSessionIndex_Type = VsiSessionIndex
_VsiSessionIndex_Object = MibTableColumn
vsiSessionIndex = _VsiSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 2),
    _VsiSessionIndex_Type()
)
vsiSessionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vsiSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionIndex.setDescription("A VSI controller discovers a set of slaves through VSI protocol. Each of the discovered slaves is bound to a protocol Session and each of these Sessions occupies a row in the vsiSessionTable. This object is the row selector. The value should remain constant after a VSI session is reinitialized.")


class _VsiSessionVpi_Type(Integer32):
    """Custom type vsiSessionVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VsiSessionVpi_Type.__name__ = "Integer32"
_VsiSessionVpi_Object = MibTableColumn
vsiSessionVpi = _VsiSessionVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 3),
    _VsiSessionVpi_Type()
)
vsiSessionVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionVpi.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionVpi.setDescription("The virtual path identifier for this VSI master-slave session. The Slave Control Link, referred to in the description of vsiLogicalControlInterface, supports an ATM control VC. This is the vpi for that link.")


class _VsiSessionVci_Type(Integer32):
    """Custom type vsiSessionVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiSessionVci_Type.__name__ = "Integer32"
_VsiSessionVci_Object = MibTableColumn
vsiSessionVci = _VsiSessionVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 4),
    _VsiSessionVci_Type()
)
vsiSessionVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionVci.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionVci.setDescription("The virtual channel identifier for this VSI master-slave session. The Slave Control Link, referred to in the description of vsiLogicalControlInterface, supports an ATM control VC. This is the vci for that link.")


class _VsiSessionSwitchId_Type(Integer32):
    """Custom type vsiSessionSwitchId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VsiSessionSwitchId_Type.__name__ = "Integer32"
_VsiSessionSwitchId_Object = MibTableColumn
vsiSessionSwitchId = _VsiSessionSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 5),
    _VsiSessionSwitchId_Type()
)
vsiSessionSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionSwitchId.setDescription("The identifier of the switch which participates in this VSI master-slave session. The switch terminates the virtual circuit identified by the vpi/vci pair referred to by vsiSessionVpi and vsiSessionVci.")
_VsiSessionSwitchName_Type = SnmpAdminString
_VsiSessionSwitchName_Object = MibTableColumn
vsiSessionSwitchName = _VsiSessionSwitchName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 6),
    _VsiSessionSwitchName_Type()
)
vsiSessionSwitchName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionSwitchName.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionSwitchName.setDescription("The IP hostname for the slave switch which is controlled by this session. This is an ascii string of maximum length 64 characters, learned from the ATM switch.")


class _VsiSessionSlaveId_Type(Integer32):
    """Custom type vsiSessionSlaveId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VsiSessionSlaveId_Type.__name__ = "Integer32"
_VsiSessionSlaveId_Object = MibTableColumn
vsiSessionSlaveId = _VsiSessionSlaveId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 7),
    _VsiSessionSlaveId_Type()
)
vsiSessionSlaveId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionSlaveId.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionSlaveId.setDescription("The identifier of the slave for this VSI master-slave session. This value is learned from the slave on the switch.")


class _VsiSessionState_Type(Integer32):
    """Custom type vsiSessionState based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("unknown", 2),
          ("configuring", 3),
          ("resyncStarting", 4),
          ("resyncUnderway", 5),
          ("resyncEnding", 6),
          ("discovery", 7),
          ("established", 8),
          ("shutdownStarting", 9))
    )


_VsiSessionState_Type.__name__ = "Integer32"
_VsiSessionState_Object = MibTableColumn
vsiSessionState = _VsiSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 8),
    _VsiSessionState_Type()
)
vsiSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionState.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionState.setDescription("The state of the VSI session. inactive(1): communications data structures for communicating with the slave have been created, but the VSI protocol has not been started. unknown(2): slave has been queried, but its configuration data has not yet been received. configuring(3): configuration data has been sent to the slave, but a response has not yet been received. resyncStarting(4): a re-sync command has been sent to the slave but a response has not yet been received. resyncUnderway(5): a re-sync command response has been received from the slave, but the network applications have not yet completed reasserting connections. resyncEnding(6): a command has been sent to end re-sync, but a response has not yet been received. discovery(7): a query has been sent to the slave for interface information, but a response has not yet been received. established(8): discovery has completed. shutdownStarting(9): the master has started an orderly shutdown of the slave.")


class _VsiSessionWindowSize_Type(Integer32):
    """Custom type vsiSessionWindowSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiSessionWindowSize_Type.__name__ = "Integer32"
_VsiSessionWindowSize_Object = MibTableColumn
vsiSessionWindowSize = _VsiSessionWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 9),
    _VsiSessionWindowSize_Type()
)
vsiSessionWindowSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionWindowSize.setDescription("The maximum number of command messages the VSI master will send before requiring a response from slave. If the value is 0, then flow control is not enabled.")


class _VsiSessionCmdsPending_Type(Gauge32):
    """Custom type vsiSessionCmdsPending based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiSessionCmdsPending_Type.__name__ = "Gauge32"
_VsiSessionCmdsPending_Object = MibTableColumn
vsiSessionCmdsPending = _VsiSessionCmdsPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 10),
    _VsiSessionCmdsPending_Type()
)
vsiSessionCmdsPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionCmdsPending.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionCmdsPending.setDescription("The number of unacknowledged command messages. The VSI master sends commands to the slave, without receiving acknowledgement, until the window size threshold has been reached. This object is a count of the number of commands that have been sent and that are awaiting acknowledgment.")


class _VsiSessionActiveId_Type(Integer32):
    """Custom type vsiSessionActiveId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VsiSessionActiveId_Type.__name__ = "Integer32"
_VsiSessionActiveId_Object = MibTableColumn
vsiSessionActiveId = _VsiSessionActiveId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 11),
    _VsiSessionActiveId_Type()
)
vsiSessionActiveId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionActiveId.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionActiveId.setDescription("ID supplied by the slave to identify the session. This value is interpreted by the master, when a change occurs, to indicate that a resync should be inititated.")


class _VsiSessionPowerupId_Type(Integer32):
    """Custom type vsiSessionPowerupId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VsiSessionPowerupId_Type.__name__ = "Integer32"
_VsiSessionPowerupId_Object = MibTableColumn
vsiSessionPowerupId = _VsiSessionPowerupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 2, 1, 12),
    _VsiSessionPowerupId_Type()
)
vsiSessionPowerupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiSessionPowerupId.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionPowerupId.setDescription("ID supplied by the slave to identify the session at powerup. This is the initial value for vsiSessionActiveId, and its default is zero. Changes in vsiSessionActiveId signal a resync.")
_VsiLogicalIfTable_Object = MibTable
vsiLogicalIfTable = _VsiLogicalIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3)
)
if mibBuilder.loadTexts:
    vsiLogicalIfTable.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfTable.setDescription("A table containing information about logical interfaces on the slave switch controlled via VSI. Logical interfaces are an abstraction of exposed, external ATM interfaces that are available for connections. When two external interfaces, represented by two logical interfaces, are paired, they provide physical paths through the switch. These physical pathways support cross-connects.")
_VsiLogicalIfEntry_Object = MibTableRow
vsiLogicalIfEntry = _VsiLogicalIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1)
)
vsiLogicalIfEntry.setIndexNames(
    (0, "CISCO-VSIMASTER-MIB", "vsiLogicalIfControllerIndex"),
    (0, "CISCO-VSIMASTER-MIB", "vsiLogicalIfIndex"),
)
if mibBuilder.loadTexts:
    vsiLogicalIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfEntry.setDescription("An entry containing information about a single VSI logical interface. Entries are instantiated and removed as signalled by the slave which controls the external interface. Each entry contains information about the capacity of cross-connects the interface can bear, cell rate, merge capability, vpi/vci ranges, and statistics. Pairs of logical interfaces support potential cross-connects that, when actualized, are represented by the vsiXCEntrys in the vsiXCTable. Logical interfaces are controlled by a designated slave, as determined by the switch. The slave is in the domain of the controller whose identity is given by vsiLogicalIfControllerIndex. This object is an opaque identifier, provided by the slave, and used as a key to identify the entry.")
_VsiLogicalIfControllerIndex_Type = VsiControllerIndex
_VsiLogicalIfControllerIndex_Object = MibTableColumn
vsiLogicalIfControllerIndex = _VsiLogicalIfControllerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 1),
    _VsiLogicalIfControllerIndex_Type()
)
vsiLogicalIfControllerIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfControllerIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfControllerIndex.setDescription("The VSI controller index of the controller through which this logical interface was learned.")
_VsiLogicalIfIndex_Type = VsiLogicalIfIndex
_VsiLogicalIfIndex_Object = MibTableColumn
vsiLogicalIfIndex = _VsiLogicalIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 2),
    _VsiLogicalIfIndex_Type()
)
vsiLogicalIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfIndex.setDescription("A unique value, greater than zero, for each VSI logical interface. Logical interface numbers are selected by the switch to be unique and persistent. The same number is preserved through power failures. This index is not the same as an ifIndex. It is an abstract number provided by the slave, representing a virtual interface, which is an identifier to be used when communicating with the slave about an interface.")
_VsiLogicalIfName_Type = SnmpAdminString
_VsiLogicalIfName_Object = MibTableColumn
vsiLogicalIfName = _VsiLogicalIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 3),
    _VsiLogicalIfName_Type()
)
vsiLogicalIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfName.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfName.setDescription("The physical descriptor of the logical interface, as reported by the VSI slave. It is distinct from ifName.")


class _VsiLogicalIfOperState_Type(Integer32):
    """Custom type vsiLogicalIfOperState based on Integer32"""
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
        *(("removed", 1),
          ("active", 2),
          ("failedExternal", 3),
          ("failedInternal", 4))
    )


_VsiLogicalIfOperState_Type.__name__ = "Integer32"
_VsiLogicalIfOperState_Object = MibTableColumn
vsiLogicalIfOperState = _VsiLogicalIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 4),
    _VsiLogicalIfOperState_Type()
)
vsiLogicalIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfOperState.setDescription("The VSI operational state of the logical interface as reported to the VSI master by the VSI slave. removed(1): the interface is not a valid interface on this controller, is not part of the controller's partition, or is not available. active(2): the interface is active and ready for use. failedExternal(3): external failure, such as a line alarm, detected. failedInternal(4): local hardware has detected a failure, making the interface unusable.")


class _VsiLogicalIfAdminState_Type(Integer32):
    """Custom type vsiLogicalIfAdminState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("up", 2),
          ("pendingDown", 3))
    )


_VsiLogicalIfAdminState_Type.__name__ = "Integer32"
_VsiLogicalIfAdminState_Object = MibTableColumn
vsiLogicalIfAdminState = _VsiLogicalIfAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 5),
    _VsiLogicalIfAdminState_Type()
)
vsiLogicalIfAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfAdminState.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfAdminState.setDescription("The current administrative (configured) state of the interface, as reported to the VSI master by the VSI slave. down(1): the interface is not a valid interface for the controller. up(2): the interface is configured for use by the controller. pendingDown(3): the interface is being removed from service, and the controller is requested to remove all connections.")
_VsiLogicalIfRxCells_Type = Counter32
_VsiLogicalIfRxCells_Object = MibTableColumn
vsiLogicalIfRxCells = _VsiLogicalIfRxCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 6),
    _VsiLogicalIfRxCells_Type()
)
vsiLogicalIfRxCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfRxCells.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfRxCells.setDescription("The number of cells received via this logical interface as reported to the VSI master by the VSI slave.")
_VsiLogicalIfTxCells_Type = Counter32
_VsiLogicalIfTxCells_Object = MibTableColumn
vsiLogicalIfTxCells = _VsiLogicalIfTxCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 7),
    _VsiLogicalIfTxCells_Type()
)
vsiLogicalIfTxCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfTxCells.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfTxCells.setDescription("The number of cells transmitted via this logical interface as reported to the VSI master by the VSI slave.")
_VsiLogicalIfRxCellsDiscarded_Type = Counter32
_VsiLogicalIfRxCellsDiscarded_Object = MibTableColumn
vsiLogicalIfRxCellsDiscarded = _VsiLogicalIfRxCellsDiscarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 8),
    _VsiLogicalIfRxCellsDiscarded_Type()
)
vsiLogicalIfRxCellsDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfRxCellsDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfRxCellsDiscarded.setDescription("The number of received cells discarded by this logical interface as reported to the VSI master by the VSI slave.")
_VsiLogicalIfTxCellsDiscarded_Type = Counter32
_VsiLogicalIfTxCellsDiscarded_Object = MibTableColumn
vsiLogicalIfTxCellsDiscarded = _VsiLogicalIfTxCellsDiscarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 9),
    _VsiLogicalIfTxCellsDiscarded_Type()
)
vsiLogicalIfTxCellsDiscarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfTxCellsDiscarded.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfTxCellsDiscarded.setDescription("The number of transmitted cells discarded by this logical interface as reported to the VSI master by the VSI slave.")
_VsiLogicalIfRxHeaderErrors_Type = Counter32
_VsiLogicalIfRxHeaderErrors_Object = MibTableColumn
vsiLogicalIfRxHeaderErrors = _VsiLogicalIfRxHeaderErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 10),
    _VsiLogicalIfRxHeaderErrors_Type()
)
vsiLogicalIfRxHeaderErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfRxHeaderErrors.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfRxHeaderErrors.setDescription("The number of cells received via this logical interface which had header errors, as reported to the VSI master by the VSI slave.")
_VsiLogicalIfRxInvalidAddrs_Type = Counter32
_VsiLogicalIfRxInvalidAddrs_Object = MibTableColumn
vsiLogicalIfRxInvalidAddrs = _VsiLogicalIfRxInvalidAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 11),
    _VsiLogicalIfRxInvalidAddrs_Type()
)
vsiLogicalIfRxInvalidAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfRxInvalidAddrs.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfRxInvalidAddrs.setDescription("The number of cells received by this logical interface which had invalid addresses, as reported to the VSI master by the VSI slave. An unknown vpi/vci value set is an example of of an invalid address.")
_VsiLogicalIfEndPointsInUse_Type = Gauge32
_VsiLogicalIfEndPointsInUse_Object = MibTableColumn
vsiLogicalIfEndPointsInUse = _VsiLogicalIfEndPointsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 12),
    _VsiLogicalIfEndPointsInUse_Type()
)
vsiLogicalIfEndPointsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfEndPointsInUse.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfEndPointsInUse.setDescription("The number of end points in use on this logical interface, as reported to the VSI master by the VSI slave. This reflects an aggregate count of input, output and bi-directional end points. If the logical interface has not been removed, but does not currently support any cross connects, this object will be reported as zero (0).")
_VsiLogicalIfAvailIngressChnls_Type = Gauge32
_VsiLogicalIfAvailIngressChnls_Object = MibTableColumn
vsiLogicalIfAvailIngressChnls = _VsiLogicalIfAvailIngressChnls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 13),
    _VsiLogicalIfAvailIngressChnls_Type()
)
vsiLogicalIfAvailIngressChnls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailIngressChnls.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailIngressChnls.setDescription("The number of ingress channels available for this logical interface, as reported to the VSI master by the VSI slave.")
_VsiLogicalIfAvailEgressChnls_Type = Gauge32
_VsiLogicalIfAvailEgressChnls_Object = MibTableColumn
vsiLogicalIfAvailEgressChnls = _VsiLogicalIfAvailEgressChnls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 14),
    _VsiLogicalIfAvailEgressChnls_Type()
)
vsiLogicalIfAvailEgressChnls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailEgressChnls.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailEgressChnls.setDescription("The number of egress channels available for this logical interface, as reported to the VSI master by the VSI slave.")
_VsiLogicalIfAvailIngressCellRate_Type = Gauge32
_VsiLogicalIfAvailIngressCellRate_Object = MibTableColumn
vsiLogicalIfAvailIngressCellRate = _VsiLogicalIfAvailIngressCellRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 15),
    _VsiLogicalIfAvailIngressCellRate_Type()
)
vsiLogicalIfAvailIngressCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailIngressCellRate.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailIngressCellRate.setDescription("The available ingress cell rate in cells/second for the logical interface, as reported to the VSI master by the VSI slave.")
_VsiLogicalIfAvailEgressCellRate_Type = Gauge32
_VsiLogicalIfAvailEgressCellRate_Object = MibTableColumn
vsiLogicalIfAvailEgressCellRate = _VsiLogicalIfAvailEgressCellRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 16),
    _VsiLogicalIfAvailEgressCellRate_Type()
)
vsiLogicalIfAvailEgressCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailEgressCellRate.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfAvailEgressCellRate.setDescription("The available egress cell rate in cells/second for the logical interface, as reported to the VSI master by the VSI slave.")
_VsiLogicalIfVcMergeSupported_Type = TruthValue
_VsiLogicalIfVcMergeSupported_Object = MibTableColumn
vsiLogicalIfVcMergeSupported = _VsiLogicalIfVcMergeSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 17),
    _VsiLogicalIfVcMergeSupported_Type()
)
vsiLogicalIfVcMergeSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfVcMergeSupported.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfVcMergeSupported.setDescription("If this object has the value true(1) then VC merge capability is supported for this logical interface. Otherwise VC merge capability is not supported on this logical interface.")
_VsiLogicalIfMulticastSupported_Type = TruthValue
_VsiLogicalIfMulticastSupported_Object = MibTableColumn
vsiLogicalIfMulticastSupported = _VsiLogicalIfMulticastSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 18),
    _VsiLogicalIfMulticastSupported_Type()
)
vsiLogicalIfMulticastSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMulticastSupported.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMulticastSupported.setDescription("If this object has the value true(1) then multicast capability is supported for this logical interface. Otherwise multicast capability is not supported on this logical interface.")
_VsiLogicalIfVpiTranslated_Type = TruthValue
_VsiLogicalIfVpiTranslated_Object = MibTableColumn
vsiLogicalIfVpiTranslated = _VsiLogicalIfVpiTranslated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 19),
    _VsiLogicalIfVpiTranslated_Type()
)
vsiLogicalIfVpiTranslated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfVpiTranslated.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfVpiTranslated.setDescription("If this object has the value true(1) then vpi values entering on this logical interface are translated at the other end of the link. This translation may be an indication that the link is supporting a tunnel. Otherwise, vpi values are not translated for traversal of the link.")
_VsiLogicalIfStrictSigRange_Type = TruthValue
_VsiLogicalIfStrictSigRange_Object = MibTableColumn
vsiLogicalIfStrictSigRange = _VsiLogicalIfStrictSigRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 20),
    _VsiLogicalIfStrictSigRange_Type()
)
vsiLogicalIfStrictSigRange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfStrictSigRange.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfStrictSigRange.setDescription("If this object has the value true(1) then signalling addresses must be in the strict advertised range for the high-address (vpi). Otherwise, signalling addresses are not so constrained.")


class _VsiLogicalIfMaxIngressCellRate_Type(Integer32):
    """Custom type vsiLogicalIfMaxIngressCellRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VsiLogicalIfMaxIngressCellRate_Type.__name__ = "Integer32"
_VsiLogicalIfMaxIngressCellRate_Object = MibTableColumn
vsiLogicalIfMaxIngressCellRate = _VsiLogicalIfMaxIngressCellRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 21),
    _VsiLogicalIfMaxIngressCellRate_Type()
)
vsiLogicalIfMaxIngressCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxIngressCellRate.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxIngressCellRate.setDescription("The maximum ingress cell rate in cells/second for the logical interface, as reported to the VSI. This value is the limiting value for vsiLogicalIfAvailIngressCellRate.")


class _VsiLogicalIfMaxEgressCellRate_Type(Integer32):
    """Custom type vsiLogicalIfMaxEgressCellRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VsiLogicalIfMaxEgressCellRate_Type.__name__ = "Integer32"
_VsiLogicalIfMaxEgressCellRate_Object = MibTableColumn
vsiLogicalIfMaxEgressCellRate = _VsiLogicalIfMaxEgressCellRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 22),
    _VsiLogicalIfMaxEgressCellRate_Type()
)
vsiLogicalIfMaxEgressCellRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxEgressCellRate.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxEgressCellRate.setDescription("The maximum egress cell rate in cells/second for the logical interface, as reported to the VSI master by the VSI slave.")


class _VsiLogicalIfMinVpi_Type(Integer32):
    """Custom type vsiLogicalIfMinVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VsiLogicalIfMinVpi_Type.__name__ = "Integer32"
_VsiLogicalIfMinVpi_Object = MibTableColumn
vsiLogicalIfMinVpi = _VsiLogicalIfMinVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 23),
    _VsiLogicalIfMinVpi_Type()
)
vsiLogicalIfMinVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMinVpi.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMinVpi.setDescription("Minimum allowed vpi value for this interface as reported by VSI slave switch.")


class _VsiLogicalIfMaxVpi_Type(Integer32):
    """Custom type vsiLogicalIfMaxVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VsiLogicalIfMaxVpi_Type.__name__ = "Integer32"
_VsiLogicalIfMaxVpi_Object = MibTableColumn
vsiLogicalIfMaxVpi = _VsiLogicalIfMaxVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 24),
    _VsiLogicalIfMaxVpi_Type()
)
vsiLogicalIfMaxVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxVpi.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxVpi.setDescription("Maximum allowed vpi value for this interface as reported by VSI slave switch.")


class _VsiLogicalIfMinVci_Type(Integer32):
    """Custom type vsiLogicalIfMinVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiLogicalIfMinVci_Type.__name__ = "Integer32"
_VsiLogicalIfMinVci_Object = MibTableColumn
vsiLogicalIfMinVci = _VsiLogicalIfMinVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 25),
    _VsiLogicalIfMinVci_Type()
)
vsiLogicalIfMinVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMinVci.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMinVci.setDescription("Minimum allowed vci value for this interface as reported by VSI slave switch.")


class _VsiLogicalIfMaxVci_Type(Integer32):
    """Custom type vsiLogicalIfMaxVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiLogicalIfMaxVci_Type.__name__ = "Integer32"
_VsiLogicalIfMaxVci_Object = MibTableColumn
vsiLogicalIfMaxVci = _VsiLogicalIfMaxVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 26),
    _VsiLogicalIfMaxVci_Type()
)
vsiLogicalIfMaxVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxVci.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfMaxVci.setDescription("Maximum allowed vci value for this interface as reported by VSI slave switch.")
_VsiLogicalControlIfIndex_Type = InterfaceIndex
_VsiLogicalControlIfIndex_Object = MibTableColumn
vsiLogicalControlIfIndex = _VsiLogicalControlIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 27),
    _VsiLogicalControlIfIndex_Type()
)
vsiLogicalControlIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalControlIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalControlIfIndex.setDescription("The interface index for the interface which controls this logical interface. This is the ifIndex of the controlling network layer interface, and is a direct manifestation of the mapping between a logical interface and the real ifIndex.")
_VsiLogicalIfSessionIndex_Type = VsiSessionIndex
_VsiLogicalIfSessionIndex_Object = MibTableColumn
vsiLogicalIfSessionIndex = _VsiLogicalIfSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 3, 1, 28),
    _VsiLogicalIfSessionIndex_Type()
)
vsiLogicalIfSessionIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiLogicalIfSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfSessionIndex.setDescription("All logical interfaces are in the domain of a VSI slave, which communicates with the VSI master through a Session. This object is a selector for an entry in the table vsiSessionTable. It is the VSI session index for the VSI session which controls this logical interface.")
_VsiXCTable_Object = MibTable
vsiXCTable = _VsiXCTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4)
)
if mibBuilder.loadTexts:
    vsiXCTable.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCTable.setDescription("A table containing information about cross-connects on the slave switch controlled via VSI. cross-connects represent virtual links across two interfaces. The participating interfaces that support these links are represented in this MIB by the vsiLogicalIfTable entries.")
_VsiXCEntry_Object = MibTableRow
vsiXCEntry = _VsiXCEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1)
)
vsiXCEntry.setIndexNames(
    (0, "CISCO-VSIMASTER-MIB", "vsiXCControllerIndex"),
    (0, "CISCO-VSIMASTER-MIB", "vsiXCLogicalIfLow"),
    (0, "CISCO-VSIMASTER-MIB", "vsiXCLogicalIfHi"),
    (0, "CISCO-VSIMASTER-MIB", "vsiXCIndex"),
)
if mibBuilder.loadTexts:
    vsiXCEntry.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCEntry.setDescription("An entry containing information about one unidirectional or bidirectional cross-connect on the slave switch controlled via VSI. A VSI controller represents an instance of a service layer accessible to a network control application. The application creates virtual links via service requests to the controller, which in turn sends commands to the VSI slave, indicating the participating logical interfaces. Conversely, links are taken down by a reverse process. Virtual link creation and deletion come about as a result of routing decisions.")
_VsiXCControllerIndex_Type = VsiControllerIndex
_VsiXCControllerIndex_Object = MibTableColumn
vsiXCControllerIndex = _VsiXCControllerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 1),
    _VsiXCControllerIndex_Type()
)
vsiXCControllerIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCControllerIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCControllerIndex.setDescription("The index of the VSI controller through which this cross-connect was instantiated. This object is the index for a vsiControllerTable entry; the controller indexed is the VSI protocol partner to the slave that is controlling the logical interfaces on which this cross-connect is supported.")
_VsiXCLogicalIfLow_Type = VsiLogicalIfIndex
_VsiXCLogicalIfLow_Object = MibTableColumn
vsiXCLogicalIfLow = _VsiXCLogicalIfLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 2),
    _VsiXCLogicalIfLow_Type()
)
vsiXCLogicalIfLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCLogicalIfLow.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCLogicalIfLow.setDescription("The VSI logical interface index for the first endpoint of the cross-connect. This object is the selector index for one of the two vsiLogicalIfTable entries that support this cross-connect. Further, this index value is constrained to be 'numerically lower than' the index value of the other vsiLogicalIfTable entry, indexed by vsiXCLogicalIfHi, supporting this cross-connect.")
_VsiXCLogicalIfHi_Type = VsiLogicalIfIndex
_VsiXCLogicalIfHi_Object = MibTableColumn
vsiXCLogicalIfHi = _VsiXCLogicalIfHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 3),
    _VsiXCLogicalIfHi_Type()
)
vsiXCLogicalIfHi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCLogicalIfHi.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCLogicalIfHi.setDescription("The VSI logical interface index for the second endpoint of the cross-connect. This object is the selector index for one of the two vsiLogicalIfTable entries that support this cross-connect. Further, this index value is constrained to be 'numerically higher than' the index value of the other vsiLogicalIfTable entry, indexed by vsiXCLogicalIfLow, supporting this cross-connect.")
_VsiXCIndex_Type = VsiXCIndex
_VsiXCIndex_Object = MibTableColumn
vsiXCIndex = _VsiXCIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 4),
    _VsiXCIndex_Type()
)
vsiXCIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCIndex.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCIndex.setDescription("A unique value greater than zero, for each cross-connect within the set of VsiXCTable entries indexed by vsiXCLogicalIfLow and vsiXCLogicalIfHi. The value should remain constant after a cross-connect is initialized. These values are assigned in sequence by the management agent, starting from one (1).")


class _VsiXCState_Type(Integer32):
    """Custom type vsiXCState based on Integer32"""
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
        *(("deleted", 1),
          ("reserved", 2),
          ("committed", 3),
          ("reservedFail", 4))
    )


_VsiXCState_Type.__name__ = "Integer32"
_VsiXCState_Object = MibTableColumn
vsiXCState = _VsiXCState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 5),
    _VsiXCState_Type()
)
vsiXCState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCState.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCState.setDescription("The operational state of the cross-connect, as reported to the VSI master by the VSI slave. deleted(1): the connection does not exist. reserved(2): connection is in the reserved state. committed(3): connection is in the committed state. reservedFail(4): connection is reserved but has an internal failure.")


class _VsiXCVpiLow_Type(Integer32):
    """Custom type vsiXCVpiLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VsiXCVpiLow_Type.__name__ = "Integer32"
_VsiXCVpiLow_Object = MibTableColumn
vsiXCVpiLow = _VsiXCVpiLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 6),
    _VsiXCVpiLow_Type()
)
vsiXCVpiLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCVpiLow.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCVpiLow.setDescription("The vpi of that endpoint of the cross-connect which terminates on the logical interface whose index is given by vsiXCLogicalIfLow.")


class _VsiXCVciLow_Type(Integer32):
    """Custom type vsiXCVciLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiXCVciLow_Type.__name__ = "Integer32"
_VsiXCVciLow_Object = MibTableColumn
vsiXCVciLow = _VsiXCVciLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 7),
    _VsiXCVciLow_Type()
)
vsiXCVciLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCVciLow.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCVciLow.setDescription("The vci of that endpoint of the cross-connect which terminates on the logical interface whose index is given by vsiXCLogicalIfLow.")


class _VsiXCVpiHi_Type(Integer32):
    """Custom type vsiXCVpiHi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VsiXCVpiHi_Type.__name__ = "Integer32"
_VsiXCVpiHi_Object = MibTableColumn
vsiXCVpiHi = _VsiXCVpiHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 8),
    _VsiXCVpiHi_Type()
)
vsiXCVpiHi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCVpiHi.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCVpiHi.setDescription("The vpi of that endpoint of the cross-connect which terminates on the logical interface whose index is given by vsiXCLogicalIfHi.")


class _VsiXCVciHi_Type(Integer32):
    """Custom type vsiXCVciHi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VsiXCVciHi_Type.__name__ = "Integer32"
_VsiXCVciHi_Object = MibTableColumn
vsiXCVciHi = _VsiXCVciHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 4, 1, 9),
    _VsiXCVciHi_Type()
)
vsiXCVciHi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vsiXCVciHi.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCVciHi.setDescription("The vci of that endpoint of the cross-connect which terminates on the logical interface whose index is given by vsiXCLogicalIfHi.")


class _VsiControllerTrapEnable_Type(TruthValue):
    """Custom type vsiControllerTrapEnable based on TruthValue"""
    defaultValue = 2


_VsiControllerTrapEnable_Type.__name__ = "TruthValue"
_VsiControllerTrapEnable_Object = MibScalar
vsiControllerTrapEnable = _VsiControllerTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 5),
    _VsiControllerTrapEnable_Type()
)
vsiControllerTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiControllerTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    vsiControllerTrapEnable.setDescription("If this object is true, both vsiControllerAdded and vsiControllerDeleted notifications are enabled.")


class _VsiSessionTrapEnable_Type(TruthValue):
    """Custom type vsiSessionTrapEnable based on TruthValue"""
    defaultValue = 2


_VsiSessionTrapEnable_Type.__name__ = "TruthValue"
_VsiSessionTrapEnable_Object = MibScalar
vsiSessionTrapEnable = _VsiSessionTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 6),
    _VsiSessionTrapEnable_Type()
)
vsiSessionTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiSessionTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    vsiSessionTrapEnable.setDescription("If this object is true, both vsiSessionUp and vsiSessionDown notifications are enabled.")


class _VsiLogicalIfTrapEnable_Type(TruthValue):
    """Custom type vsiLogicalIfTrapEnable based on TruthValue"""
    defaultValue = 2


_VsiLogicalIfTrapEnable_Type.__name__ = "TruthValue"
_VsiLogicalIfTrapEnable_Object = MibScalar
vsiLogicalIfTrapEnable = _VsiLogicalIfTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 7),
    _VsiLogicalIfTrapEnable_Type()
)
vsiLogicalIfTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiLogicalIfTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    vsiLogicalIfTrapEnable.setDescription("If this object is true, both vsiLogicalIfUp and vsiLogicalIfDown notifications are enabled.")


class _VsiXCTrapEnable_Type(TruthValue):
    """Custom type vsiXCTrapEnable based on TruthValue"""
    defaultValue = 2


_VsiXCTrapEnable_Type.__name__ = "TruthValue"
_VsiXCTrapEnable_Object = MibScalar
vsiXCTrapEnable = _VsiXCTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 8),
    _VsiXCTrapEnable_Type()
)
vsiXCTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiXCTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    vsiXCTrapEnable.setDescription("If this object is true, both vsiXCFailed and vsiLcnExhaustionNotice notifications are enabled.")


class _VsiVSITrapEnable_Type(TruthValue):
    """Custom type vsiVSITrapEnable based on TruthValue"""
    defaultValue = 2


_VsiVSITrapEnable_Type.__name__ = "TruthValue"
_VsiVSITrapEnable_Object = MibScalar
vsiVSITrapEnable = _VsiVSITrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 1, 9),
    _VsiVSITrapEnable_Type()
)
vsiVSITrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vsiVSITrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    vsiVSITrapEnable.setDescription("If this object is true, all of vsiControllerTrapEnable, vsiSessionTrapEnable, vsiLogicalIfTrapEnable, and vsiXCTrapEnable are also set to true. This allows for enabling and disabling all notifications as a group.")
_CiscoVsiMasterNotifications_ObjectIdentity = ObjectIdentity
ciscoVsiMasterNotifications = _CiscoVsiMasterNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2)
)
_CiscoVsiMasterConformance_ObjectIdentity = ObjectIdentity
ciscoVsiMasterConformance = _CiscoVsiMasterConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3)
)
_CiscoVsiMasterGroups_ObjectIdentity = ObjectIdentity
ciscoVsiMasterGroups = _CiscoVsiMasterGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 1)
)
_CiscoVsiMasterCompliances_ObjectIdentity = ObjectIdentity
ciscoVsiMasterCompliances = _CiscoVsiMasterCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 2)
)

# Managed Objects groups

ciscoVsiMasterGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 1, 1)
)
ciscoVsiMasterGeneralGroup.setObjects(
      *(("CISCO-VSIMASTER-MIB", "vsiControllerIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiControllerId"),
        ("CISCO-VSIMASTER-MIB", "vsiCrossConnects"),
        ("CISCO-VSIMASTER-MIB", "vsiControllerType"),
        ("CISCO-VSIMASTER-MIB", "vsiBaseVersionSupported"),
        ("CISCO-VSIMASTER-MIB", "vsiTopVersionSupported"),
        ("CISCO-VSIMASTER-MIB", "vsiVersionInUse"),
        ("CISCO-VSIMASTER-MIB", "vsiSpecifiedVersion"),
        ("CISCO-VSIMASTER-MIB", "vsiControlInterface"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalControlInterface"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionVpi"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionVci"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionSwitchId"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionSwitchName"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionSlaveId"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionState"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionWindowSize"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionCmdsPending"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionActiveId"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionPowerupId"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfControllerIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfName"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfOperState"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfAdminState"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfRxCells"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfTxCells"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfRxCellsDiscarded"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfTxCellsDiscarded"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfRxHeaderErrors"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfRxInvalidAddrs"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfEndPointsInUse"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfAvailIngressChnls"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfAvailEgressChnls"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfAvailIngressCellRate"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfAvailEgressCellRate"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMaxIngressCellRate"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMaxEgressCellRate"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfVcMergeSupported"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMulticastSupported"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfVpiTranslated"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfStrictSigRange"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMinVpi"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMaxVpi"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMinVci"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfMaxVci"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalControlIfIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfSessionIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiXCControllerIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiXCLogicalIfLow"),
        ("CISCO-VSIMASTER-MIB", "vsiXCLogicalIfHi"),
        ("CISCO-VSIMASTER-MIB", "vsiXCIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiXCState"),
        ("CISCO-VSIMASTER-MIB", "vsiXCVpiLow"),
        ("CISCO-VSIMASTER-MIB", "vsiXCVciLow"),
        ("CISCO-VSIMASTER-MIB", "vsiXCVpiHi"),
        ("CISCO-VSIMASTER-MIB", "vsiXCVciHi"))
)
if mibBuilder.loadTexts:
    ciscoVsiMasterGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVsiMasterGeneralGroup.setDescription("Objects that apply to all VSI Master implementations.")

ciscoVsi2MasterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 1, 2)
)
ciscoVsi2MasterGroup.setObjects(
      *(("CISCO-VSIMASTER-MIB", "vsiControlIfIpAddress"),
        ("CISCO-VSIMASTER-MIB", "vsiAvailableChnlWarnThreshold"),
        ("CISCO-VSIMASTER-MIB", "vsiAvailableChnlAlarmThreshold"),
        ("CISCO-VSIMASTER-MIB", "vsiAvailableChnlThresholdStatus"))
)
if mibBuilder.loadTexts:
    ciscoVsi2MasterGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVsi2MasterGroup.setDescription("Objects that apply to all VSI Master implementations.")

ciscoVsi2AlarmControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 1, 3)
)
ciscoVsi2AlarmControlGroup.setObjects(
      *(("CISCO-VSIMASTER-MIB", "vsiControllerTrapEnable"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionTrapEnable"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfTrapEnable"),
        ("CISCO-VSIMASTER-MIB", "vsiXCTrapEnable"),
        ("CISCO-VSIMASTER-MIB", "vsiVSITrapEnable"))
)
if mibBuilder.loadTexts:
    ciscoVsi2AlarmControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVsi2AlarmControlGroup.setDescription("Collection of objects needed to control (enable and disable) the generation of associated Notifications.")


# Notification objects

vsiControllerAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 1)
)
vsiControllerAdded.setObjects(
    ("CISCO-VSIMASTER-MIB", "vsiControllerType")
)
if mibBuilder.loadTexts:
    vsiControllerAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiControllerAdded.setDescription("This notification is generated when a vsiMasterControllerEntry is added to the vsiMasterControllerTable. The vsiControllerType object identifies the type and instance of the entry that was added. The agent will not generate this notification if the vsiControllerTrapEnable object is equal to 'false'.")

vsiControllerDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 2)
)
vsiControllerDeleted.setObjects(
    ("CISCO-VSIMASTER-MIB", "vsiControllerType")
)
if mibBuilder.loadTexts:
    vsiControllerDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiControllerDeleted.setDescription("This notification is generated when a vsiMasterControllerEntry is deleted from the vsiMasterControllerTable. The vsiControllerType object identifies the type and instance of the entry that was deleted. The agent will not generate this notification if the vsiControllerTrapEnable object is equal to 'false'.")

vsiSessionUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 3)
)
vsiSessionUp.setObjects(
    ("CISCO-VSIMASTER-MIB", "vsiSessionState")
)
if mibBuilder.loadTexts:
    vsiSessionUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiSessionUp.setDescription("This notification is generated when the vsiSessionState object transitions to the established(8) state. The vsiSessionState object identifies the state and instance of the session, after the session has made the transition that caused the notification to be generated. The agent will not generate this notification if the vsiSessionTrapEnable object is equal to 'false'.")

vsiSessionDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 4)
)
vsiSessionDown.setObjects(
    ("CISCO-VSIMASTER-MIB", "vsiSessionState")
)
if mibBuilder.loadTexts:
    vsiSessionDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiSessionDown.setDescription("This notification is generated when the vsiSessionState object transitions from any of unknown(1), configuring(2), or established(8) state to shutdownStarting(9) states. This notification is also generated when the vsiSessionState transitions from configuring(2) or established(8) state to the unknown(1) state. The vsiSessionState object identifies the state and instance of the session, after the session has made the transition that caused the notification to be generated. The agent will not generate this notification if the vsiSessionTrapEnable object is equal to 'false'.")

vsiLogicalIfUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 5)
)
vsiLogicalIfUp.setObjects(
    ("CISCO-VSIMASTER-MIB", "vsiLogicalIfOperState")
)
if mibBuilder.loadTexts:
    vsiLogicalIfUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiLogicalIfUp.setDescription("This notification is generated when the vsiLogicalIfOperState object transitions to the active(2) state. The vsiLogicalIfOperState object identifies the state and instance of the logical interface, after the logical interface has made the transition that caused the notification to be generated. The agent will not generate this notification if the vsiLogicalIfTrapEnable object is equal to 'false'.")

vsiLogicalIfDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 6)
)
vsiLogicalIfDown.setObjects(
    ("CISCO-VSIMASTER-MIB", "vsiLogicalIfOperState")
)
if mibBuilder.loadTexts:
    vsiLogicalIfDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiLogicalIfDown.setDescription("This notification is generated when the vsiLogicalIfOperState object transitions from the active(2) state to either the failedExternal(3) or failedInternal(4) state. The vsiLogicalIfOperState object identifies the state and instance of the logical interface, after the logical interface has made the transition that caused the notification to be generated. The agent will not generate this notification if the vsiLogicalIfTrapEnable object is equal to 'false'.")

vsiXCFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 7)
)
vsiXCFailed.setObjects(
      *(("CISCO-VSIMASTER-MIB", "vsiXCControllerIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiXCLogicalIfLow"),
        ("CISCO-VSIMASTER-MIB", "vsiXCLogicalIfHi"))
)
if mibBuilder.loadTexts:
    vsiXCFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiXCFailed.setDescription("This notification is generated when an attempt to create a cross-connect fails. Failure means the slave has answered a connect command with a nak, reject, or error response. The vsiXCControllerIndex object identifies the VsiControllerIndex of the VSI controller through which the cross-connect was attempted. The vsiXCLogicalIfLow object provides the lower valued VsiLogicalIfIndex of the logical interface on which the cross-connect was attempted. The vsiXCLogicalIfHi object provides the higher valued VsiLogicalIfIndex of the logical interface on which the cross-connect was attempted. The agent will not generate this notification if the vsiXCTrapEnable object is equal to 'false'.")

vsiLcnExhaustionNotice = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 2, 8)
)
vsiLcnExhaustionNotice.setObjects(
      *(("CISCO-VSIMASTER-MIB", "vsiControllerIndex"),
        ("CISCO-VSIMASTER-MIB", "vsiAvailableChnlThresholdStatus"))
)
if mibBuilder.loadTexts:
    vsiLcnExhaustionNotice.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vsiLcnExhaustionNotice.setDescription("As cross-connects on logical interfaces are instantiated or released, and available channel counts are respectively diminished or augmented, there is a potential for the available channel counts to cross a threshold. The threshold value may be crossed in the positive direction as the available channel count is rising, or in a negative direction as the available channel count is falling. The threshold values are described as the vsiAvailableChnlWarnThreshold and the vsiAvailableChnlAlarmThreshold objects. The vsiControllerIndex identifies the controller domain in which the threshold event took place. The vsiAvailableChnlThresholdStatus indicates the particular kind of threshold crossing that occurred. When comparison with vsiAvailableChnlWarnThreshold indicates a negative crossing, this notification, with vsiAvailableChnlThresholdStatus:warning(1) is emitted. When comparison with vsiAvailableChnlAlarmThreshold indicates a negative threshold violation, this notification, with vsiAvailableChnlThresholdStatus:alarm(2) is emitted. When comparison with vsiAvailableChnlWarnThreshold indicates a positive threshold crossing, and if the preceeding vsiLcnExhaustionNotice had been sent with the vsiAvailableChnlThresholdStatus:alarm(2) parameter, this notification, with vsiAvailableChnlThresholdStatus:recovery(3) is emitted. The agent will not generate this notification if the vsiXCTrapEnable is equal to 'false'.")


# Notifications groups

ciscoVsi2MasterNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 1, 4)
)
ciscoVsi2MasterNotificationGroup.setObjects(
      *(("CISCO-VSIMASTER-MIB", "vsiControllerAdded"),
        ("CISCO-VSIMASTER-MIB", "vsiControllerDeleted"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionUp"),
        ("CISCO-VSIMASTER-MIB", "vsiSessionDown"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfUp"),
        ("CISCO-VSIMASTER-MIB", "vsiLogicalIfDown"),
        ("CISCO-VSIMASTER-MIB", "vsiXCFailed"),
        ("CISCO-VSIMASTER-MIB", "vsiLcnExhaustionNotice"))
)
if mibBuilder.loadTexts:
    ciscoVsi2MasterNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVsi2MasterNotificationGroup.setDescription("Set of notifications implemented in this module.")


# Agent capabilities


# Module compliance

ciscoVsiMasterModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 2, 1)
)
ciscoVsiMasterModuleCompliance.setObjects(
    ("CISCO-VSIMASTER-MIB", "ciscoVsiMasterGeneralGroup")
)
if mibBuilder.loadTexts:
    ciscoVsiMasterModuleCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVsiMasterModuleCompliance.setDescription("The basic implentation requirements for agents that support this VSI Master MIB.")

ciscoVsi2MasterModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 162, 3, 2, 2)
)
ciscoVsi2MasterModuleCompliance.setObjects(
      *(("CISCO-VSIMASTER-MIB", "ciscoVsiMasterGeneralGroup"),
        ("CISCO-VSIMASTER-MIB", "ciscoVsi2MasterGroup"),
        ("CISCO-VSIMASTER-MIB", "ciscoVsi2AlarmControlGroup"),
        ("CISCO-VSIMASTER-MIB", "ciscoVsi2MasterNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoVsi2MasterModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVsi2MasterModuleCompliance.setDescription("The implentation requirements for agents that support the VSI Master MIB with Notifications.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VSIMASTER-MIB",
    **{"VsiControllerIndex": VsiControllerIndex,
       "VsiSessionIndex": VsiSessionIndex,
       "VsiLogicalIfIndex": VsiLogicalIfIndex,
       "VsiXCIndex": VsiXCIndex,
       "ciscoVsiMasterMIB": ciscoVsiMasterMIB,
       "ciscoVsiMasterObjects": ciscoVsiMasterObjects,
       "vsiMasterControllerTable": vsiMasterControllerTable,
       "vsiMasterControllerEntry": vsiMasterControllerEntry,
       "vsiControllerIndex": vsiControllerIndex,
       "vsiControllerId": vsiControllerId,
       "vsiCrossConnects": vsiCrossConnects,
       "vsiControllerType": vsiControllerType,
       "vsiBaseVersionSupported": vsiBaseVersionSupported,
       "vsiTopVersionSupported": vsiTopVersionSupported,
       "vsiVersionInUse": vsiVersionInUse,
       "vsiSpecifiedVersion": vsiSpecifiedVersion,
       "vsiControlInterface": vsiControlInterface,
       "vsiLogicalControlInterface": vsiLogicalControlInterface,
       "vsiControlIfIpAddress": vsiControlIfIpAddress,
       "vsiAvailableChnlWarnThreshold": vsiAvailableChnlWarnThreshold,
       "vsiAvailableChnlAlarmThreshold": vsiAvailableChnlAlarmThreshold,
       "vsiAvailableChnlThresholdStatus": vsiAvailableChnlThresholdStatus,
       "vsiSessionTable": vsiSessionTable,
       "vsiSessionEntry": vsiSessionEntry,
       "vsiSessionControllerIndex": vsiSessionControllerIndex,
       "vsiSessionIndex": vsiSessionIndex,
       "vsiSessionVpi": vsiSessionVpi,
       "vsiSessionVci": vsiSessionVci,
       "vsiSessionSwitchId": vsiSessionSwitchId,
       "vsiSessionSwitchName": vsiSessionSwitchName,
       "vsiSessionSlaveId": vsiSessionSlaveId,
       "vsiSessionState": vsiSessionState,
       "vsiSessionWindowSize": vsiSessionWindowSize,
       "vsiSessionCmdsPending": vsiSessionCmdsPending,
       "vsiSessionActiveId": vsiSessionActiveId,
       "vsiSessionPowerupId": vsiSessionPowerupId,
       "vsiLogicalIfTable": vsiLogicalIfTable,
       "vsiLogicalIfEntry": vsiLogicalIfEntry,
       "vsiLogicalIfControllerIndex": vsiLogicalIfControllerIndex,
       "vsiLogicalIfIndex": vsiLogicalIfIndex,
       "vsiLogicalIfName": vsiLogicalIfName,
       "vsiLogicalIfOperState": vsiLogicalIfOperState,
       "vsiLogicalIfAdminState": vsiLogicalIfAdminState,
       "vsiLogicalIfRxCells": vsiLogicalIfRxCells,
       "vsiLogicalIfTxCells": vsiLogicalIfTxCells,
       "vsiLogicalIfRxCellsDiscarded": vsiLogicalIfRxCellsDiscarded,
       "vsiLogicalIfTxCellsDiscarded": vsiLogicalIfTxCellsDiscarded,
       "vsiLogicalIfRxHeaderErrors": vsiLogicalIfRxHeaderErrors,
       "vsiLogicalIfRxInvalidAddrs": vsiLogicalIfRxInvalidAddrs,
       "vsiLogicalIfEndPointsInUse": vsiLogicalIfEndPointsInUse,
       "vsiLogicalIfAvailIngressChnls": vsiLogicalIfAvailIngressChnls,
       "vsiLogicalIfAvailEgressChnls": vsiLogicalIfAvailEgressChnls,
       "vsiLogicalIfAvailIngressCellRate": vsiLogicalIfAvailIngressCellRate,
       "vsiLogicalIfAvailEgressCellRate": vsiLogicalIfAvailEgressCellRate,
       "vsiLogicalIfVcMergeSupported": vsiLogicalIfVcMergeSupported,
       "vsiLogicalIfMulticastSupported": vsiLogicalIfMulticastSupported,
       "vsiLogicalIfVpiTranslated": vsiLogicalIfVpiTranslated,
       "vsiLogicalIfStrictSigRange": vsiLogicalIfStrictSigRange,
       "vsiLogicalIfMaxIngressCellRate": vsiLogicalIfMaxIngressCellRate,
       "vsiLogicalIfMaxEgressCellRate": vsiLogicalIfMaxEgressCellRate,
       "vsiLogicalIfMinVpi": vsiLogicalIfMinVpi,
       "vsiLogicalIfMaxVpi": vsiLogicalIfMaxVpi,
       "vsiLogicalIfMinVci": vsiLogicalIfMinVci,
       "vsiLogicalIfMaxVci": vsiLogicalIfMaxVci,
       "vsiLogicalControlIfIndex": vsiLogicalControlIfIndex,
       "vsiLogicalIfSessionIndex": vsiLogicalIfSessionIndex,
       "vsiXCTable": vsiXCTable,
       "vsiXCEntry": vsiXCEntry,
       "vsiXCControllerIndex": vsiXCControllerIndex,
       "vsiXCLogicalIfLow": vsiXCLogicalIfLow,
       "vsiXCLogicalIfHi": vsiXCLogicalIfHi,
       "vsiXCIndex": vsiXCIndex,
       "vsiXCState": vsiXCState,
       "vsiXCVpiLow": vsiXCVpiLow,
       "vsiXCVciLow": vsiXCVciLow,
       "vsiXCVpiHi": vsiXCVpiHi,
       "vsiXCVciHi": vsiXCVciHi,
       "vsiControllerTrapEnable": vsiControllerTrapEnable,
       "vsiSessionTrapEnable": vsiSessionTrapEnable,
       "vsiLogicalIfTrapEnable": vsiLogicalIfTrapEnable,
       "vsiXCTrapEnable": vsiXCTrapEnable,
       "vsiVSITrapEnable": vsiVSITrapEnable,
       "ciscoVsiMasterNotifications": ciscoVsiMasterNotifications,
       "vsiControllerAdded": vsiControllerAdded,
       "vsiControllerDeleted": vsiControllerDeleted,
       "vsiSessionUp": vsiSessionUp,
       "vsiSessionDown": vsiSessionDown,
       "vsiLogicalIfUp": vsiLogicalIfUp,
       "vsiLogicalIfDown": vsiLogicalIfDown,
       "vsiXCFailed": vsiXCFailed,
       "vsiLcnExhaustionNotice": vsiLcnExhaustionNotice,
       "ciscoVsiMasterConformance": ciscoVsiMasterConformance,
       "ciscoVsiMasterGroups": ciscoVsiMasterGroups,
       "ciscoVsiMasterGeneralGroup": ciscoVsiMasterGeneralGroup,
       "ciscoVsi2MasterGroup": ciscoVsi2MasterGroup,
       "ciscoVsi2AlarmControlGroup": ciscoVsi2AlarmControlGroup,
       "ciscoVsi2MasterNotificationGroup": ciscoVsi2MasterNotificationGroup,
       "ciscoVsiMasterCompliances": ciscoVsiMasterCompliances,
       "ciscoVsiMasterModuleCompliance": ciscoVsiMasterModuleCompliance,
       "ciscoVsi2MasterModuleCompliance": ciscoVsi2MasterModuleCompliance}
)
