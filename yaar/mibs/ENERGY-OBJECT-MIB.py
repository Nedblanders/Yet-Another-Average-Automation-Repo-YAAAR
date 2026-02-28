# SNMP MIB module (ENERGY-OBJECT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ENERGY-OBJECT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:29:19 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(PowerStateSet,) = mibBuilder.importSymbols(
    "IANAPowerStateSet-MIB",
    "PowerStateSet")

(OwnerString,) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

energyObjectMib = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 229)
)
if mibBuilder.loadTexts:
    energyObjectMib.setRevisions(
        ("2015-02-09 00:00",)
    )
if mibBuilder.loadTexts:
    energyObjectMib.setLastUpdated("201502090000Z")
if mibBuilder.loadTexts:
    energyObjectMib.setOrganization("IETF EMAN Working Group")
if mibBuilder.loadTexts:
    energyObjectMib.setContactInfo("WG charter: http://datatracker.ietf.org/wg/eman/charter/ Mailing Lists: General Discussion: eman@ietf.org To Subscribe: https://www.ietf.org/mailman/listinfo/eman Archive: http://www.ietf.org/mail-archive/web/eman Editors: Mouli Chandramouli Cisco Systems, Inc. Sarjapur Outer Ring Road Bangalore 560103 India Phone: +91 80 4429 2409 Email: moulchan@cisco.com Brad Schoening 44 Rivers Edge Drive Little Silver, NJ 07739 United States Email: brad.schoening@verizon.net Juergen Quittek NEC Europe, Ltd. NEC Laboratories Europe Network Research Division Kurfuersten-Anlage 36 Heidelberg 69115 Germany Phone: +49 6221 4342-115 Email: quittek@neclab.eu Thomas Dietz NEC Europe, Ltd. NEC Laboratories Europe Network Research Division Kurfuersten-Anlage 36 69115 Heidelberg Germany Phone: +49 6221 4342-128 Email: Thomas.Dietz@nw.neclab.eu Benoit Claise Cisco Systems, Inc. De Kleetlaan 6a b1 Degem 1831 Belgium Phone: +32 2 704 5622 Email: bclaise@cisco.com")
if mibBuilder.loadTexts:
    energyObjectMib.setDescription("Copyright (c) 2015 IETF Trust and the persons identified as authors of the code. All rights reserved. Redistribution and use in source and binary forms, with or without modification, is permitted pursuant to, and subject to the license terms contained in, the Simplified BSD License set forth in Section 4.c of the IETF Trust's Legal Provisions Relating to IETF Documents (http://trustee.ietf.org/license-info). This MIB is used to monitor power and energy in devices. The tables eoMeterCapabilitiesTable and eoPowerTable are a sparse extension of the eoTable from the ENERGY-OBJECT-CONTEXT-MIB. As a requirement, [RFC7461] SHOULD be implemented. Module Compliance of ENTITY-MIB v4 with respect to entity4CRCompliance MUST be supported which requires implementation of 4 MIB objects: entPhysicalIndex, entPhysicalClass, entPhysicalName and entPhysicalUUID.")


# Types definitions


# TEXTUAL-CONVENTIONS



class UnitMultiplier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-24,
              -21,
              -18,
              -15,
              -12,
              -9,
              -6,
              -3,
              0,
              3,
              6,
              9,
              12,
              15,
              18,
              21,
              24)
        )
    )
    namedValues = NamedValues(
        *(("yocto", -24),
          ("zepto", -21),
          ("atto", -18),
          ("femto", -15),
          ("pico", -12),
          ("nano", -9),
          ("micro", -6),
          ("milli", -3),
          ("units", 0),
          ("kilo", 3),
          ("mega", 6),
          ("giga", 9),
          ("tera", 12),
          ("peta", 15),
          ("exa", 18),
          ("zetta", 21),
          ("yotta", 24))
    )

    if mibBuilder.loadTexts:
        description = "The Unit Multiplier is an integer value that represents the IEEE 61850 Annex A units multiplier associated with the integer units used to measure the power or energy. For example, when used with eoPowerUnitMultiplier, -3 represents 10^-3 or milliwatts."
    if mibBuilder.loadTexts:
        reference = "The International System of Units (SI), National Institute of Standards and Technology, Spec. Publ. 330, August 1991."


# MIB Managed Objects in the order of their OIDs

_EnergyObjectMibNotifs_ObjectIdentity = ObjectIdentity
energyObjectMibNotifs = _EnergyObjectMibNotifs_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 229, 0)
)


class _EoPowerEnableStatusNotification_Type(TruthValue):
    """Custom type eoPowerEnableStatusNotification based on TruthValue"""
    defaultValue = 2


_EoPowerEnableStatusNotification_Type.__name__ = "TruthValue"
_EoPowerEnableStatusNotification_Object = MibScalar
eoPowerEnableStatusNotification = _EoPowerEnableStatusNotification_Object(
    (1, 3, 6, 1, 2, 1, 229, 0, 1),
    _EoPowerEnableStatusNotification_Type()
)
eoPowerEnableStatusNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    eoPowerEnableStatusNotification.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerEnableStatusNotification.setDescription("This object controls whether the system produces notifications for eoPowerStateChange. A false value will prevent these notifications from being generated.")
_EnergyObjectMibObjects_ObjectIdentity = ObjectIdentity
energyObjectMibObjects = _EnergyObjectMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 229, 1)
)
_EoMeterCapabilitiesTable_Object = MibTable
eoMeterCapabilitiesTable = _EoMeterCapabilitiesTable_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 1)
)
if mibBuilder.loadTexts:
    eoMeterCapabilitiesTable.setStatus("current")
if mibBuilder.loadTexts:
    eoMeterCapabilitiesTable.setDescription("This table is useful for helping applications determine the monitoring capabilities supported by the local management agents. It is possible for applications to know which tables are usable without going through a trial-and-error process.")
_EoMeterCapabilitiesEntry_Object = MibTableRow
eoMeterCapabilitiesEntry = _EoMeterCapabilitiesEntry_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 1, 1)
)
eoMeterCapabilitiesEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    eoMeterCapabilitiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    eoMeterCapabilitiesEntry.setDescription("An entry describes the metering capability of an Energy Object.")


class _EoMeterCapability_Type(Bits):
    """Custom type eoMeterCapability based on Bits"""
    namedValues = NamedValues(
        *(("none", 0),
          ("powermetering", 1),
          ("energymetering", 2),
          ("powerattributes", 3))
    )

_EoMeterCapability_Type.__name__ = "Bits"
_EoMeterCapability_Object = MibTableColumn
eoMeterCapability = _EoMeterCapability_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 1, 1, 1),
    _EoMeterCapability_Type()
)
eoMeterCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoMeterCapability.setStatus("current")
if mibBuilder.loadTexts:
    eoMeterCapability.setDescription("An indication of the energy-monitoring capabilities supported by this agent. This object use a BITS syntax and indicates the MIB groups supported by the probe. By reading the value of this object, it is possible to determine the MIB tables supported.")
_EoPowerTable_Object = MibTable
eoPowerTable = _EoPowerTable_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2)
)
if mibBuilder.loadTexts:
    eoPowerTable.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerTable.setDescription("This table lists Energy Objects.")
_EoPowerEntry_Object = MibTableRow
eoPowerEntry = _EoPowerEntry_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1)
)
eoPowerEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    eoPowerEntry.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerEntry.setDescription("An entry describes the power usage of an Energy Object.")
_EoPower_Type = Integer32
_EoPower_Object = MibTableColumn
eoPower = _EoPower_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 1),
    _EoPower_Type()
)
eoPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPower.setStatus("current")
if mibBuilder.loadTexts:
    eoPower.setUnits("watts")
if mibBuilder.loadTexts:
    eoPower.setDescription("This object indicates the power measured for the Energy Object. For alternating current, this value is obtained as an average over fixed number of AC cycles. This value is specified in SI units of watts with the magnitude of watts (milliwatts, kilowatts, etc.) indicated separately in eoPowerUnitMultiplier. The accuracy of the measurement is specified in eoPowerAccuracy. The direction of power flow is indicated by the sign on eoPower. If the Energy Object is consuming power, the eoPower value will be positive. If the Energy Object is producing power, the eoPower value will be negative. The eoPower MUST be less than or equal to the maximum power that can be consumed at the Power State specified by eoPowerState. The eoPowerMeasurementCaliber object specifies how the usage value reported by eoPower was obtained. The eoPower value must report 0 if the eoPowerMeasurementCaliber is 'unavailable'. For devices that cannot measure or report power, this option can be used.")
_EoPowerNameplate_Type = Unsigned32
_EoPowerNameplate_Object = MibTableColumn
eoPowerNameplate = _EoPowerNameplate_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 2),
    _EoPowerNameplate_Type()
)
eoPowerNameplate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerNameplate.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerNameplate.setUnits("watts")
if mibBuilder.loadTexts:
    eoPowerNameplate.setDescription("This object indicates the rated maximum consumption for the fully populated Energy Object. The nameplate power requirements are the maximum power numbers given in SI watts and, in almost all cases, are well above the expected operational consumption. Nameplate power is widely used for power provisioning. This value is specified in either units of watts or voltage and current. The units are therefore SI watts or equivalent Volt-Amperes with the magnitude (milliwatts, kilowatts, etc.) indicated separately in eoPowerUnitMultiplier.")
_EoPowerUnitMultiplier_Type = UnitMultiplier
_EoPowerUnitMultiplier_Object = MibTableColumn
eoPowerUnitMultiplier = _EoPowerUnitMultiplier_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 3),
    _EoPowerUnitMultiplier_Type()
)
eoPowerUnitMultiplier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerUnitMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerUnitMultiplier.setDescription("The magnitude of watts for the usage value in eoPower and eoPowerNameplate.")


class _EoPowerAccuracy_Type(Integer32):
    """Custom type eoPowerAccuracy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_EoPowerAccuracy_Type.__name__ = "Integer32"
_EoPowerAccuracy_Object = MibTableColumn
eoPowerAccuracy = _EoPowerAccuracy_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 4),
    _EoPowerAccuracy_Type()
)
eoPowerAccuracy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerAccuracy.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerAccuracy.setUnits("hundredths of percent")
if mibBuilder.loadTexts:
    eoPowerAccuracy.setDescription("This object indicates a percentage value, in hundredths of a percent, representing the assumed accuracy of the usage reported by eoPower. For example, the value 1010 means the reported usage is accurate to +/- 10.1 percent. This value is zero if the accuracy is unknown or not applicable based upon the measurement method. ANSI and IEC define the following accuracy classes for power measurement: IEC 62053-22 60044-1 class 0.1, 0.2, 0.5, 1 3. ANSI C12.20 class 0.2, 0.5")


class _EoPowerMeasurementCaliber_Type(Integer32):
    """Custom type eoPowerMeasurementCaliber based on Integer32"""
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
        *(("unavailable", 1),
          ("unknown", 2),
          ("actual", 3),
          ("estimated", 4),
          ("static", 5))
    )


_EoPowerMeasurementCaliber_Type.__name__ = "Integer32"
_EoPowerMeasurementCaliber_Object = MibTableColumn
eoPowerMeasurementCaliber = _EoPowerMeasurementCaliber_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 5),
    _EoPowerMeasurementCaliber_Type()
)
eoPowerMeasurementCaliber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerMeasurementCaliber.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerMeasurementCaliber.setDescription("This object specifies how the usage value reported by eoPower was obtained: - unavailable(1): Indicates that the usage is not available. In such a case, the eoPower value must be 0 for devices that cannot measure or report power this option can be used. - unknown(2): Indicates that the way the usage was determined is unknown. In some cases, entities report aggregate power on behalf of another device. In such cases it is not known whether the usage reported is actual, estimated, or static. - actual(3): Indicates that the reported usage was measured by the entity through some hardware or direct physical means. The usage data reported is not estimated or static but is the measured consumption rate. - estimated(4): Indicates that the usage was not determined by physical measurement. The value is a derivation based upon the device type, state, and/or current utilization using some algorithm or heuristic. It is presumed that the entity's state and current configuration were used to compute the value. - static(5): Indicates that the usage was not determined by physical measurement, algorithm, or derivation. The usage was reported based upon external tables, specifications, and/or model information. For example, a PC Model X draws 200W, while a PC Model Y draws 210W.")


class _EoPowerCurrentType_Type(Integer32):
    """Custom type eoPowerCurrentType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ac", 1),
          ("dc", 2),
          ("unknown", 3))
    )


_EoPowerCurrentType_Type.__name__ = "Integer32"
_EoPowerCurrentType_Object = MibTableColumn
eoPowerCurrentType = _EoPowerCurrentType_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 6),
    _EoPowerCurrentType_Type()
)
eoPowerCurrentType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerCurrentType.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerCurrentType.setDescription("This object indicates whether the eoPower for the Energy Object reports alternating current 'ac', direct current 'dc', or that the current type is unknown.")
_EoPowerMeasurementLocal_Type = TruthValue
_EoPowerMeasurementLocal_Object = MibTableColumn
eoPowerMeasurementLocal = _EoPowerMeasurementLocal_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 7),
    _EoPowerMeasurementLocal_Type()
)
eoPowerMeasurementLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerMeasurementLocal.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerMeasurementLocal.setDescription("This object indicates the source of power measurement and can be useful when modeling the power usage of attached devices. The power measurement can be performed by the entity itself or the power measurement of the entity can be reported by another trusted entity using a protocol extension. A value of true indicates the measurement is performed by the entity, whereas false indicates that the measurement was performed by another entity.")
_EoPowerAdminState_Type = PowerStateSet
_EoPowerAdminState_Object = MibTableColumn
eoPowerAdminState = _EoPowerAdminState_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 8),
    _EoPowerAdminState_Type()
)
eoPowerAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    eoPowerAdminState.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerAdminState.setDescription("This object specifies the desired Power State and the Power State Set for the Energy Object. Note that other(0) is not a Power State Set and unknown(255) is not a Power State as such, but simply an indication that the Power State of the Energy Object is unknown. Possible values of eoPowerAdminState within the Power State Set are registered at IANA. A current list of assignments can be found at <http://www.iana.org/assignments/power-state-sets>")
_EoPowerOperState_Type = PowerStateSet
_EoPowerOperState_Object = MibTableColumn
eoPowerOperState = _EoPowerOperState_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 9),
    _EoPowerOperState_Type()
)
eoPowerOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerOperState.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerOperState.setDescription("This object specifies the current operational Power State and the Power State Set for the Energy Object. other(0) is not a Power State Set and unknown(255) is not a Power State as such, but simply an indication that the Power State of the Energy Object is unknown. Possible values of eoPowerOperState within the Power State Set are registered at IANA. A current list of assignments can be found at <http://www.iana.org/assignments/power-state-sets>")


class _EoPowerStateEnterReason_Type(OwnerString):
    """Custom type eoPowerStateEnterReason based on OwnerString"""
    defaultValue = OctetString("")


_EoPowerStateEnterReason_Type.__name__ = "OwnerString"
_EoPowerStateEnterReason_Object = MibTableColumn
eoPowerStateEnterReason = _EoPowerStateEnterReason_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 2, 1, 10),
    _EoPowerStateEnterReason_Type()
)
eoPowerStateEnterReason.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    eoPowerStateEnterReason.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateEnterReason.setDescription("This string object describes the reason for the eoPowerAdminState transition. Alternatively, this string may contain with the entity that configured this Energy Object to this Power State.")
_EoPowerStateTable_Object = MibTable
eoPowerStateTable = _EoPowerStateTable_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3)
)
if mibBuilder.loadTexts:
    eoPowerStateTable.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateTable.setDescription("This table enumerates the maximum power usage, in watts, for every single supported Power State of each Energy Object. This table has cross-reference with the eoPowerTable, containing rows describing each Power State for the corresponding Energy Object. For every Energy Object in the eoPowerTable, there is a corresponding entry in this table.")
_EoPowerStateEntry_Object = MibTableRow
eoPowerStateEntry = _EoPowerStateEntry_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3, 1)
)
eoPowerStateEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "ENERGY-OBJECT-MIB", "eoPowerStateIndex"),
)
if mibBuilder.loadTexts:
    eoPowerStateEntry.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateEntry.setDescription("A eoPowerStateEntry extends a corresponding eoPowerEntry. This entry displays max usage values at every single possible Power State supported by the Energy Object. For example, given the values of a Energy Object corresponding to a maximum usage of 0 W at the state emanmechoff, 8 W at state 6 (ready), 11 W at state emanmediumMinus, and 11 W at state emanhigh: State MaxUsage Units emanmechoff 0 W emansoftoff 0 W emanhibernate 0 W emansleep 0 W emanstandby 0 W emanready 8 W emanlowMinus 8 W emanlow 11 W emanmediumMinus 11 W emanmedium 11 W emanhighMinus 11 W emnanhigh 11 W Furthermore, this table also includes the total time in each Power State, along with the number of times a particular Power State was entered.")
_EoPowerStateIndex_Type = PowerStateSet
_EoPowerStateIndex_Object = MibTableColumn
eoPowerStateIndex = _EoPowerStateIndex_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3, 1, 1),
    _EoPowerStateIndex_Type()
)
eoPowerStateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    eoPowerStateIndex.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateIndex.setDescription("This object specifies the index of the Power State of the Energy Object within a Power State Set. The semantics of the specific Power State can be obtained from the Power State Set definition.")
_EoPowerStateMaxPower_Type = Integer32
_EoPowerStateMaxPower_Object = MibTableColumn
eoPowerStateMaxPower = _EoPowerStateMaxPower_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3, 1, 2),
    _EoPowerStateMaxPower_Type()
)
eoPowerStateMaxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerStateMaxPower.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateMaxPower.setUnits("watts")
if mibBuilder.loadTexts:
    eoPowerStateMaxPower.setDescription("This object indicates the maximum power for the Energy Object at the particular Power State. This value is specified in SI units of watts with the magnitude of the units (milliwatts, kilowatts, etc.) indicated separately in eoPowerStatePowerUnitMultiplier. If the maximum power is not known for a certain Power State, then the value is encoded as 0xFFFFFFFF. For Power States not enumerated, the value of eoPowerStateMaxPower might be interpolated by using the next highest supported Power State.")
_EoPowerStatePowerUnitMultiplier_Type = UnitMultiplier
_EoPowerStatePowerUnitMultiplier_Object = MibTableColumn
eoPowerStatePowerUnitMultiplier = _EoPowerStatePowerUnitMultiplier_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3, 1, 3),
    _EoPowerStatePowerUnitMultiplier_Type()
)
eoPowerStatePowerUnitMultiplier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerStatePowerUnitMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStatePowerUnitMultiplier.setDescription("The magnitude of watts for the usage value in eoPowerStateMaxPower.")
_EoPowerStateTotalTime_Type = TimeTicks
_EoPowerStateTotalTime_Object = MibTableColumn
eoPowerStateTotalTime = _EoPowerStateTotalTime_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3, 1, 4),
    _EoPowerStateTotalTime_Type()
)
eoPowerStateTotalTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerStateTotalTime.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateTotalTime.setDescription("This object indicates the total time in hundredths of a second that the Energy Object has been in this power state since the last reset, as specified in the sysUpTime.")
_EoPowerStateEnterCount_Type = Counter32
_EoPowerStateEnterCount_Object = MibTableColumn
eoPowerStateEnterCount = _EoPowerStateEnterCount_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 3, 1, 5),
    _EoPowerStateEnterCount_Type()
)
eoPowerStateEnterCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoPowerStateEnterCount.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerStateEnterCount.setDescription("This object indicates how often the Energy Object has entered this power state, since the last reset of the device as specified in the sysUpTime.")
_EoEnergyParametersTable_Object = MibTable
eoEnergyParametersTable = _EoEnergyParametersTable_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4)
)
if mibBuilder.loadTexts:
    eoEnergyParametersTable.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersTable.setDescription("This table is used to configure the parameters for energy measurement collection in the table eoEnergyTable. This table allows the configuration of different measurement settings on the same Energy Object. Implementation of this table only makes sense for Energy Objects that an eoPowerMeasurementCaliber of actual.")
_EoEnergyParametersEntry_Object = MibTableRow
eoEnergyParametersEntry = _EoEnergyParametersEntry_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1)
)
eoEnergyParametersEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "ENERGY-OBJECT-MIB", "eoEnergyParametersIndex"),
)
if mibBuilder.loadTexts:
    eoEnergyParametersEntry.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersEntry.setDescription("An entry controls an energy measurement in eoEnergyTable.")


class _EoEnergyParametersIndex_Type(Integer32):
    """Custom type eoEnergyParametersIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_EoEnergyParametersIndex_Type.__name__ = "Integer32"
_EoEnergyParametersIndex_Object = MibTableColumn
eoEnergyParametersIndex = _EoEnergyParametersIndex_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 2),
    _EoEnergyParametersIndex_Type()
)
eoEnergyParametersIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    eoEnergyParametersIndex.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersIndex.setDescription("This object specifies the index of the Energy Parameters setting for collection of energy measurements for an Energy Object. An Energy Object can have multiple eoEnergyParametersIndex, depending on the capabilities of the Energy Object")


class _EoEnergyParametersIntervalLength_Type(TimeInterval):
    """Custom type eoEnergyParametersIntervalLength based on TimeInterval"""
    defaultValue = 90000


_EoEnergyParametersIntervalLength_Type.__name__ = "TimeInterval"
_EoEnergyParametersIntervalLength_Object = MibTableColumn
eoEnergyParametersIntervalLength = _EoEnergyParametersIntervalLength_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 3),
    _EoEnergyParametersIntervalLength_Type()
)
eoEnergyParametersIntervalLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalLength.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalLength.setDescription("This object indicates the length of time in hundredths of a second over which to compute the average eoEnergyConsumed measurement in the eoEnergyTable table. The computation is based on the Energy Object's internal sampling rate of power consumed or produced by the Energy Object. The sampling rate is the rate at which the Energy Object can read the power usage and may differ based on device capabilities. The average energy consumption is then computed over the length of the interval. The default value of 15 minutes is a common interval used in industry.")


class _EoEnergyParametersIntervalNumber_Type(Unsigned32):
    """Custom type eoEnergyParametersIntervalNumber based on Unsigned32"""
    defaultValue = 10


_EoEnergyParametersIntervalNumber_Type.__name__ = "Unsigned32"
_EoEnergyParametersIntervalNumber_Object = MibTableColumn
eoEnergyParametersIntervalNumber = _EoEnergyParametersIntervalNumber_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 4),
    _EoEnergyParametersIntervalNumber_Type()
)
eoEnergyParametersIntervalNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalNumber.setDescription("The number of intervals maintained in the eoEnergyTable. Each interval is characterized by a specific eoEnergyCollectionStartTime, used as an index to the table eoEnergyTable. Whenever the maximum number of entries is reached, the measurement over the new interval replaces the oldest measurement. There is one exception to this rule: when the eoEnergyMaxConsumed and/or eoEnergyMaxProduced are in (one of) the two oldest measurement(s), they are left untouched and the next oldest measurement is replaced.")


class _EoEnergyParametersIntervalMode_Type(Integer32):
    """Custom type eoEnergyParametersIntervalMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("period", 1),
          ("sliding", 2),
          ("total", 3))
    )


_EoEnergyParametersIntervalMode_Type.__name__ = "Integer32"
_EoEnergyParametersIntervalMode_Object = MibTableColumn
eoEnergyParametersIntervalMode = _EoEnergyParametersIntervalMode_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 5),
    _EoEnergyParametersIntervalMode_Type()
)
eoEnergyParametersIntervalMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalMode.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalMode.setDescription("A control object to define the mode of interval calculation for the computation of the average eoEnergyConsumed or eoEnergyProvided measurement in the eoEnergyTable table. A mode of period(1) specifies non-overlapping periodic measurements. A mode of sliding(2) specifies overlapping sliding windows where the interval between the start of one interval and the next is defined in eoEnergyParametersIntervalWindow. A mode of total(3) specifies non-periodic measurement. In this mode only one interval is used as this is a continuous measurement since the last reset. The value of eoEnergyParametersIntervalNumber should be (1) one and eoEnergyParametersIntervalLength is ignored.")
_EoEnergyParametersIntervalWindow_Type = TimeInterval
_EoEnergyParametersIntervalWindow_Object = MibTableColumn
eoEnergyParametersIntervalWindow = _EoEnergyParametersIntervalWindow_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 6),
    _EoEnergyParametersIntervalWindow_Type()
)
eoEnergyParametersIntervalWindow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalWindow.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersIntervalWindow.setDescription("The length of the duration window between the starting time of one sliding window and the next starting time in hundredths of seconds, used to compute the average of eoEnergyConsumed, eoEnergyProvided measurements in the eoEnergyTable table. This is valid only when the eoEnergyParametersIntervalMode is sliding(2). The eoEnergyParametersIntervalWindow value should be a multiple of eoEnergyParametersSampleRate.")


class _EoEnergyParametersSampleRate_Type(Unsigned32):
    """Custom type eoEnergyParametersSampleRate based on Unsigned32"""
    defaultValue = 1000


_EoEnergyParametersSampleRate_Type.__name__ = "Unsigned32"
_EoEnergyParametersSampleRate_Object = MibTableColumn
eoEnergyParametersSampleRate = _EoEnergyParametersSampleRate_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 7),
    _EoEnergyParametersSampleRate_Type()
)
eoEnergyParametersSampleRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersSampleRate.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersSampleRate.setUnits("Milliseconds")
if mibBuilder.loadTexts:
    eoEnergyParametersSampleRate.setDescription("The sampling rate, in milliseconds, at which the Energy Object should poll power usage in order to compute the average eoEnergyConsumed, eoEnergyProvided measurements in the table eoEnergyTable. The Energy Object should initially set this sampling rate to a reasonable value, i.e., a compromise between intervals that will provide good accuracy by not being too long, but not so short that they affect the Energy Object performance by requesting continuous polling. If the sampling rate is unknown, the value 0 is reported. The sampling rate should be selected so that eoEnergyParametersIntervalWindow is a multiple of eoEnergyParametersSampleRate. The default value is one second.")


class _EoEnergyParametersStorageType_Type(StorageType):
    """Custom type eoEnergyParametersStorageType based on StorageType"""
    defaultValue = 3


_EoEnergyParametersStorageType_Type.__name__ = "StorageType"
_EoEnergyParametersStorageType_Object = MibTableColumn
eoEnergyParametersStorageType = _EoEnergyParametersStorageType_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 8),
    _EoEnergyParametersStorageType_Type()
)
eoEnergyParametersStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersStorageType.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersStorageType.setDescription("This variable indicates the storage type for this row.")
_EoEnergyParametersStatus_Type = RowStatus
_EoEnergyParametersStatus_Object = MibTableColumn
eoEnergyParametersStatus = _EoEnergyParametersStatus_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 4, 1, 9),
    _EoEnergyParametersStatus_Type()
)
eoEnergyParametersStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    eoEnergyParametersStatus.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyParametersStatus.setDescription("The status of this row. The eoEnergyParametersStatus is used to start or stop energy usage logging. An entry status may not be active(1) unless all objects in the entry have an appropriate value. If this object is not equal to active, all associated usage-data logged into the eoEnergyTable will be deleted. The data can be destroyed by setting up the eoEnergyParametersStatus to destroy.")
_EoEnergyTable_Object = MibTable
eoEnergyTable = _EoEnergyTable_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5)
)
if mibBuilder.loadTexts:
    eoEnergyTable.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyTable.setDescription("This table lists Energy Object energy measurements. Entries in this table are only created if the corresponding value of object eoPowerMeasurementCaliber is active(3), i.e., if the power is actually metered.")
_EoEnergyEntry_Object = MibTableRow
eoEnergyEntry = _EoEnergyEntry_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1)
)
eoEnergyEntry.setIndexNames(
    (0, "ENERGY-OBJECT-MIB", "eoEnergyParametersIndex"),
    (0, "ENERGY-OBJECT-MIB", "eoEnergyCollectionStartTime"),
)
if mibBuilder.loadTexts:
    eoEnergyEntry.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyEntry.setDescription("An entry describing energy measurements.")
_EoEnergyCollectionStartTime_Type = TimeTicks
_EoEnergyCollectionStartTime_Object = MibTableColumn
eoEnergyCollectionStartTime = _EoEnergyCollectionStartTime_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 1),
    _EoEnergyCollectionStartTime_Type()
)
eoEnergyCollectionStartTime.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    eoEnergyCollectionStartTime.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyCollectionStartTime.setUnits("hundredths of a second")
if mibBuilder.loadTexts:
    eoEnergyCollectionStartTime.setReference("RFC 3418: Management Information Base (MIB) for the Simple Network Management Protocol (SNMP)")
if mibBuilder.loadTexts:
    eoEnergyCollectionStartTime.setDescription("The time (in hundredths of a second) since the network management portion of the system was last re-initialized, as specified in the sysUpTime RFC 3418. This object specifies the start time of the energy measurement sample.")
_EoEnergyConsumed_Type = Unsigned32
_EoEnergyConsumed_Object = MibTableColumn
eoEnergyConsumed = _EoEnergyConsumed_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 2),
    _EoEnergyConsumed_Type()
)
eoEnergyConsumed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyConsumed.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyConsumed.setUnits("Watt-hours")
if mibBuilder.loadTexts:
    eoEnergyConsumed.setDescription("This object indicates the energy consumed in units of watt-hours for the Energy Object over the defined interval. This value is specified in the common billing units of watt-hours with the magnitude of watt-hours kWh, MWh, etc.) indicated separately in eoEnergyUnitMultiplier.")
_EoEnergyProvided_Type = Unsigned32
_EoEnergyProvided_Object = MibTableColumn
eoEnergyProvided = _EoEnergyProvided_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 3),
    _EoEnergyProvided_Type()
)
eoEnergyProvided.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyProvided.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyProvided.setUnits("Watt-hours")
if mibBuilder.loadTexts:
    eoEnergyProvided.setDescription("This object indicates the energy produced in units of watt-hours for the Energy Object over the defined interval. This value is specified in the common billing units of watt-hours with the magnitude of watt-hours (kWh, MWh, etc.) indicated separately in eoEnergyUnitMultiplier.")
_EoEnergyStored_Type = Unsigned32
_EoEnergyStored_Object = MibTableColumn
eoEnergyStored = _EoEnergyStored_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 4),
    _EoEnergyStored_Type()
)
eoEnergyStored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyStored.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyStored.setUnits("Watt-hours")
if mibBuilder.loadTexts:
    eoEnergyStored.setDescription("This object indicates the difference of the energy consumed and energy produced for an Energy Object in units of watt-hours for the Energy Object over the defined interval. This value is specified in the common billing units of watt-hours with the magnitude of watt-hours (kWh, MWh, etc.) indicated separately in eoEnergyUnitMultiplier.")
_EoEnergyUnitMultiplier_Type = UnitMultiplier
_EoEnergyUnitMultiplier_Object = MibTableColumn
eoEnergyUnitMultiplier = _EoEnergyUnitMultiplier_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 5),
    _EoEnergyUnitMultiplier_Type()
)
eoEnergyUnitMultiplier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyUnitMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyUnitMultiplier.setDescription("This object is the magnitude of watt-hours for the energy field in eoEnergyConsumed, eoEnergyProvided, eoEnergyStored, eoEnergyMaxConsumed, and eoEnergyMaxProduced.")


class _EoEnergyAccuracy_Type(Integer32):
    """Custom type eoEnergyAccuracy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_EoEnergyAccuracy_Type.__name__ = "Integer32"
_EoEnergyAccuracy_Object = MibTableColumn
eoEnergyAccuracy = _EoEnergyAccuracy_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 6),
    _EoEnergyAccuracy_Type()
)
eoEnergyAccuracy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyAccuracy.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyAccuracy.setUnits("hundredths of percent")
if mibBuilder.loadTexts:
    eoEnergyAccuracy.setDescription("This object indicates a percentage accuracy, in hundredths of a percent, of Energy usage reporting. eoEnergyAccuracy is applicable to all Energy measurements in the eoEnergyTable. For example, 1010 means the reported usage is accurate to +/- 10.1 percent. This value is zero if the accuracy is unknown.")
_EoEnergyMaxConsumed_Type = Unsigned32
_EoEnergyMaxConsumed_Object = MibTableColumn
eoEnergyMaxConsumed = _EoEnergyMaxConsumed_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 7),
    _EoEnergyMaxConsumed_Type()
)
eoEnergyMaxConsumed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyMaxConsumed.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyMaxConsumed.setUnits("Watt-hours")
if mibBuilder.loadTexts:
    eoEnergyMaxConsumed.setDescription("This object is the maximum energy observed in eoEnergyConsumed since the monitoring started or was reinitialized. This value is specified in the common billing units of watt-hours with the magnitude of watt-hours (kWh, MWh, etc.) indicated separately in eoEnergyUnitMultiplier.")
_EoEnergyMaxProduced_Type = Unsigned32
_EoEnergyMaxProduced_Object = MibTableColumn
eoEnergyMaxProduced = _EoEnergyMaxProduced_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 8),
    _EoEnergyMaxProduced_Type()
)
eoEnergyMaxProduced.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyMaxProduced.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyMaxProduced.setUnits("Watt-hours")
if mibBuilder.loadTexts:
    eoEnergyMaxProduced.setDescription("This object is the maximum energy ever observed in eoEnergyEnergyProduced since the monitoring started. This value is specified in the units of watt-hours with the magnitude of watt-hours (kWh, MWh, etc.) indicated separately in eoEnergyEnergyUnitMultiplier.")
_EoEnergyDiscontinuityTime_Type = TimeStamp
_EoEnergyDiscontinuityTime_Object = MibTableColumn
eoEnergyDiscontinuityTime = _EoEnergyDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 229, 1, 5, 1, 9),
    _EoEnergyDiscontinuityTime_Type()
)
eoEnergyDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    eoEnergyDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    eoEnergyDiscontinuityTime.setReference("RFC 3418: Management Information Base (MIB) for the Simple Network Management Protocol (SNMP)")
if mibBuilder.loadTexts:
    eoEnergyDiscontinuityTime.setDescription("The value of sysUpTime RFC 3418 on the most recent occasion at which any one or more of this entity's energy counters in this table suffered a discontinuity: eoEnergyConsumed, eoEnergyProvided or eoEnergyStored. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_EnergyObjectMibConform_ObjectIdentity = ObjectIdentity
energyObjectMibConform = _EnergyObjectMibConform_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 229, 2)
)
_EnergyObjectMibCompliances_ObjectIdentity = ObjectIdentity
energyObjectMibCompliances = _EnergyObjectMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 229, 2, 1)
)
_EnergyObjectMibGroups_ObjectIdentity = ObjectIdentity
energyObjectMibGroups = _EnergyObjectMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 229, 2, 2)
)

# Managed Objects groups

energyObjectMibTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 1)
)
energyObjectMibTableGroup.setObjects(
      *(("ENERGY-OBJECT-MIB", "eoPower"),
        ("ENERGY-OBJECT-MIB", "eoPowerNameplate"),
        ("ENERGY-OBJECT-MIB", "eoPowerUnitMultiplier"),
        ("ENERGY-OBJECT-MIB", "eoPowerAccuracy"),
        ("ENERGY-OBJECT-MIB", "eoPowerMeasurementCaliber"),
        ("ENERGY-OBJECT-MIB", "eoPowerCurrentType"),
        ("ENERGY-OBJECT-MIB", "eoPowerMeasurementLocal"),
        ("ENERGY-OBJECT-MIB", "eoPowerAdminState"),
        ("ENERGY-OBJECT-MIB", "eoPowerOperState"),
        ("ENERGY-OBJECT-MIB", "eoPowerStateEnterReason"))
)
if mibBuilder.loadTexts:
    energyObjectMibTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    energyObjectMibTableGroup.setDescription("This group contains the collection of all the objects related to the Energy Object.")

energyObjectMibStateTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 2)
)
energyObjectMibStateTableGroup.setObjects(
      *(("ENERGY-OBJECT-MIB", "eoPowerStateMaxPower"),
        ("ENERGY-OBJECT-MIB", "eoPowerStatePowerUnitMultiplier"),
        ("ENERGY-OBJECT-MIB", "eoPowerStateTotalTime"),
        ("ENERGY-OBJECT-MIB", "eoPowerStateEnterCount"))
)
if mibBuilder.loadTexts:
    energyObjectMibStateTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    energyObjectMibStateTableGroup.setDescription("This group contains the collection of all the objects related to the Power State.")

energyObjectMibEnergyParametersTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 3)
)
energyObjectMibEnergyParametersTableGroup.setObjects(
      *(("ENERGY-OBJECT-MIB", "eoEnergyParametersIntervalLength"),
        ("ENERGY-OBJECT-MIB", "eoEnergyParametersIntervalNumber"),
        ("ENERGY-OBJECT-MIB", "eoEnergyParametersIntervalMode"),
        ("ENERGY-OBJECT-MIB", "eoEnergyParametersIntervalWindow"),
        ("ENERGY-OBJECT-MIB", "eoEnergyParametersSampleRate"),
        ("ENERGY-OBJECT-MIB", "eoEnergyParametersStorageType"),
        ("ENERGY-OBJECT-MIB", "eoEnergyParametersStatus"))
)
if mibBuilder.loadTexts:
    energyObjectMibEnergyParametersTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    energyObjectMibEnergyParametersTableGroup.setDescription("This group contains the collection of all the objects related to the configuration of the Energy Table.")

energyObjectMibEnergyTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 4)
)
energyObjectMibEnergyTableGroup.setObjects(
      *(("ENERGY-OBJECT-MIB", "eoEnergyConsumed"),
        ("ENERGY-OBJECT-MIB", "eoEnergyProvided"),
        ("ENERGY-OBJECT-MIB", "eoEnergyStored"),
        ("ENERGY-OBJECT-MIB", "eoEnergyUnitMultiplier"),
        ("ENERGY-OBJECT-MIB", "eoEnergyAccuracy"),
        ("ENERGY-OBJECT-MIB", "eoEnergyMaxConsumed"),
        ("ENERGY-OBJECT-MIB", "eoEnergyMaxProduced"),
        ("ENERGY-OBJECT-MIB", "eoEnergyDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    energyObjectMibEnergyTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    energyObjectMibEnergyTableGroup.setDescription("This group contains the collection of all the objects related to the Energy Table.")

energyObjectMibMeterCapabilitiesTableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 5)
)
energyObjectMibMeterCapabilitiesTableGroup.setObjects(
    ("ENERGY-OBJECT-MIB", "eoMeterCapability")
)
if mibBuilder.loadTexts:
    energyObjectMibMeterCapabilitiesTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    energyObjectMibMeterCapabilitiesTableGroup.setDescription("This group contains the object indicating the capability of the Energy Object")

eoPowerEnableStatusNotificationGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 6)
)
eoPowerEnableStatusNotificationGroup.setObjects(
    ("ENERGY-OBJECT-MIB", "eoPowerEnableStatusNotification")
)
if mibBuilder.loadTexts:
    eoPowerEnableStatusNotificationGroup.setStatus("current")
if mibBuilder.loadTexts:
    eoPowerEnableStatusNotificationGroup.setDescription("The collection of objects that are used to enable notification.")


# Notification objects

eoPowerStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 229, 0, 2)
)
eoPowerStateChange.setObjects(
      *(("ENERGY-OBJECT-MIB", "eoPowerAdminState"),
        ("ENERGY-OBJECT-MIB", "eoPowerOperState"),
        ("ENERGY-OBJECT-MIB", "eoPowerStateEnterReason"))
)
if mibBuilder.loadTexts:
    eoPowerStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    eoPowerStateChange.setDescription("The SNMP entity generates the eoPowerStateChange when the values of eoPowerAdminState or eoPowerOperState, in the context of the Power State Set, have changed for the Energy Object represented by the entPhysicalIndex.")


# Notifications groups

energyObjectMibNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 229, 2, 2, 7)
)
energyObjectMibNotifGroup.setObjects(
    ("ENERGY-OBJECT-MIB", "eoPowerStateChange")
)
if mibBuilder.loadTexts:
    energyObjectMibNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    energyObjectMibNotifGroup.setDescription("This group contains the notifications for the Monitoring and Control MIB for Power and Energy.")


# Agent capabilities


# Module compliance

energyObjectMibFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 229, 2, 1, 1)
)
energyObjectMibFullCompliance.setObjects(
      *(("ENERGY-OBJECT-MIB", "energyObjectMibTableGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibStateTableGroup"),
        ("ENERGY-OBJECT-MIB", "eoPowerEnableStatusNotificationGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibNotifGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibEnergyTableGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibEnergyParametersTableGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibMeterCapabilitiesTableGroup"))
)
if mibBuilder.loadTexts:
    energyObjectMibFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    energyObjectMibFullCompliance.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB. Module Compliance of RFC 6933 with respect to entity4CRCompliance MUST be supported, which requires implementation of four MIB objects: entPhysicalIndex, entPhysicalClass, entPhysicalName and entPhysicalUUID.")
if mibBuilder.loadTexts:
    energyObjectMibFullCompliance.setReference("RFC 6933: Entity MIB (Version 4)")

energyObjectMibReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 229, 2, 1, 2)
)
energyObjectMibReadOnlyCompliance.setObjects(
      *(("ENERGY-OBJECT-MIB", "energyObjectMibTableGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibStateTableGroup"),
        ("ENERGY-OBJECT-MIB", "energyObjectMibNotifGroup"))
)
if mibBuilder.loadTexts:
    energyObjectMibReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    energyObjectMibReadOnlyCompliance.setDescription("When this MIB is implemented without support for read-create (i.e., in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but cannot be configured with this MIB. Module Compliance of [RFC6933] with respect to entity4CRCompliance MUST be supported which requires implementation of 4 MIB objects: entPhysicalIndex, entPhysicalClass, entPhysicalName and entPhysicalUUID.")
if mibBuilder.loadTexts:
    energyObjectMibReadOnlyCompliance.setReference("RFC 6933: Entity MIB (Version 4)")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ENERGY-OBJECT-MIB",
    **{"UnitMultiplier": UnitMultiplier,
       "energyObjectMib": energyObjectMib,
       "energyObjectMibNotifs": energyObjectMibNotifs,
       "eoPowerEnableStatusNotification": eoPowerEnableStatusNotification,
       "eoPowerStateChange": eoPowerStateChange,
       "energyObjectMibObjects": energyObjectMibObjects,
       "eoMeterCapabilitiesTable": eoMeterCapabilitiesTable,
       "eoMeterCapabilitiesEntry": eoMeterCapabilitiesEntry,
       "eoMeterCapability": eoMeterCapability,
       "eoPowerTable": eoPowerTable,
       "eoPowerEntry": eoPowerEntry,
       "eoPower": eoPower,
       "eoPowerNameplate": eoPowerNameplate,
       "eoPowerUnitMultiplier": eoPowerUnitMultiplier,
       "eoPowerAccuracy": eoPowerAccuracy,
       "eoPowerMeasurementCaliber": eoPowerMeasurementCaliber,
       "eoPowerCurrentType": eoPowerCurrentType,
       "eoPowerMeasurementLocal": eoPowerMeasurementLocal,
       "eoPowerAdminState": eoPowerAdminState,
       "eoPowerOperState": eoPowerOperState,
       "eoPowerStateEnterReason": eoPowerStateEnterReason,
       "eoPowerStateTable": eoPowerStateTable,
       "eoPowerStateEntry": eoPowerStateEntry,
       "eoPowerStateIndex": eoPowerStateIndex,
       "eoPowerStateMaxPower": eoPowerStateMaxPower,
       "eoPowerStatePowerUnitMultiplier": eoPowerStatePowerUnitMultiplier,
       "eoPowerStateTotalTime": eoPowerStateTotalTime,
       "eoPowerStateEnterCount": eoPowerStateEnterCount,
       "eoEnergyParametersTable": eoEnergyParametersTable,
       "eoEnergyParametersEntry": eoEnergyParametersEntry,
       "eoEnergyParametersIndex": eoEnergyParametersIndex,
       "eoEnergyParametersIntervalLength": eoEnergyParametersIntervalLength,
       "eoEnergyParametersIntervalNumber": eoEnergyParametersIntervalNumber,
       "eoEnergyParametersIntervalMode": eoEnergyParametersIntervalMode,
       "eoEnergyParametersIntervalWindow": eoEnergyParametersIntervalWindow,
       "eoEnergyParametersSampleRate": eoEnergyParametersSampleRate,
       "eoEnergyParametersStorageType": eoEnergyParametersStorageType,
       "eoEnergyParametersStatus": eoEnergyParametersStatus,
       "eoEnergyTable": eoEnergyTable,
       "eoEnergyEntry": eoEnergyEntry,
       "eoEnergyCollectionStartTime": eoEnergyCollectionStartTime,
       "eoEnergyConsumed": eoEnergyConsumed,
       "eoEnergyProvided": eoEnergyProvided,
       "eoEnergyStored": eoEnergyStored,
       "eoEnergyUnitMultiplier": eoEnergyUnitMultiplier,
       "eoEnergyAccuracy": eoEnergyAccuracy,
       "eoEnergyMaxConsumed": eoEnergyMaxConsumed,
       "eoEnergyMaxProduced": eoEnergyMaxProduced,
       "eoEnergyDiscontinuityTime": eoEnergyDiscontinuityTime,
       "energyObjectMibConform": energyObjectMibConform,
       "energyObjectMibCompliances": energyObjectMibCompliances,
       "energyObjectMibFullCompliance": energyObjectMibFullCompliance,
       "energyObjectMibReadOnlyCompliance": energyObjectMibReadOnlyCompliance,
       "energyObjectMibGroups": energyObjectMibGroups,
       "energyObjectMibTableGroup": energyObjectMibTableGroup,
       "energyObjectMibStateTableGroup": energyObjectMibStateTableGroup,
       "energyObjectMibEnergyParametersTableGroup": energyObjectMibEnergyParametersTableGroup,
       "energyObjectMibEnergyTableGroup": energyObjectMibEnergyTableGroup,
       "energyObjectMibMeterCapabilitiesTableGroup": energyObjectMibMeterCapabilitiesTableGroup,
       "eoPowerEnableStatusNotificationGroup": eoPowerEnableStatusNotificationGroup,
       "energyObjectMibNotifGroup": energyObjectMibNotifGroup}
)
