# SNMP MIB module (CISCO-POWER-ETHERNET-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-POWER-ETHERNET-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:30 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

(pethMainPseGroupIndex,
 pethPsePortEntry,
 pethPsePortGroupIndex,
 pethPsePortIndex) = mibBuilder.importSymbols(
    "POWER-ETHERNET-MIB",
    "pethMainPseGroupIndex",
    "pethPsePortEntry",
    "pethPsePortGroupIndex",
    "pethPsePortIndex")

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

ciscoPowerEthernetExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402)
)
if mibBuilder.loadTexts:
    ciscoPowerEthernetExtMIB.setRevisions(
        ("2018-01-19 00:00",
         "2013-07-10 00:00",
         "2011-07-18 00:00",
         "2009-12-04 00:00",
         "2007-04-12 00:00",
         "2007-02-02 00:00",
         "2005-06-10 00:00",
         "2004-04-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPowerEthernetExtMIB.setLastUpdated("201801190000Z")
if mibBuilder.loadTexts:
    ciscoPowerEthernetExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPowerEthernetExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPowerEthernetExtMIB.setDescription("A MIB module for extending the POWER-ETHERNET-MIB (RFC3621) to add objects which provide additional management information about Power Sourcing Equipment (PSE) not available in POWER-ETHERNET-MIB. Glossary Power Sourcing Equipment (PSE) These are devices supplying electrical power to other equipment. They are, for example, inline power switches, inline power daughterboards and power patch panels. Powered Device (PD) These are devices receiving their electrical power supply from Power Sourcing Equipment. They are, for example, IP telephones and wireless access points or bridges.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CpeExtLldpPwrType(TextualConvention, Integer32):
    status = "current"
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
        *(("type1Pd", 1),
          ("type1Pse", 2),
          ("type2Pd", 3),
          ("type2Pse", 4))
    )

    if mibBuilder.loadTexts:
        description = "The requested Data Terminal Equipment (DTE) Power via Media Dependent Interface (MDI) type based on Data Link Layer (DLL) power classification. In Data Link Layer power classification, the PSE and PD perform power negotiation using the Link Layer Discovery Protocol (LLDP) as soon as the data link is established. It has finer power resolution than the Physical Layer power classification and has the ability for the PSE and PD to participate in dynamic power allocation wherein allocated power to the PD may change one or more times during PD operation. 'type1Pd' - A PD that advertises a power draw less than or equal to 12.95 W (at the PD). 'type1Pse' - A PSE that is designed to support a Type 1 PD. 'type2Pd' - A PD that advertises a power draw greater than 12.95 W (at the PD). 'type2Pse - A PSE that is designed to support either a Type 1 or a Type 2 PD."


class CpeExtLldpPwrSrc(TextualConvention, Integer32):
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
        *(("pseAndLocal", 1),
          ("local", 2),
          ("pse", 3),
          ("backupSrc", 4),
          ("primarySrc", 5),
          ("unknown", 6))
    )

    if mibBuilder.loadTexts:
        description = "The power source of the PD or PSE port which implements the LLDP based Data Link Layer power classification. 'pseAndLocal' - A PD powered both locally and by a PSE. 'local' - A PD powered locally only. 'pse' - A PD powered by a PSE only. 'backupSrc' - A PSE powered by a backup power source. 'primarySrc' - A PSE powered by its primary power source. 'unknown' - A PD or PSE where the power source is unknown."


class CpeExtPwrPriority(TextualConvention, Integer32):
    status = "current"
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
        *(("critical", 1),
          ("high", 2),
          ("low", 3),
          ("unknown", 4))
    )

    if mibBuilder.loadTexts:
        description = "The power priority for the PD on the PSE port which implements the LLDP based Data Link Layer power classification. 'critical' - power priority is at critical level. 'high' - power priority is at high level. 'low' - power priority is at low level. 'unknown' - power priority level is unknown."


class CpeExtLldpPwrClassOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("class0", 1),
          ("class1", 2),
          ("class2", 3),
          ("class3", 4),
          ("class4", 5))
    )

    if mibBuilder.loadTexts:
        description = "The power class of the PD or PSE port that implements the LLDP based Data Link Layer power classification 'unknown' - power classification of the powered devices is unknown. 'class0' - power classification of the powered devices is class 0 in IEEE specifications. 'class1' - power classification of the powered devices is class 1 in IEEE specifications. 'class2' - power classification of the powered devices is class 2 in IEEE specifications. 'class3' - power classification of the powered devices is class 3 in IEEE specifications. 'class4' - power classification of the powered devices is class 4 in IEEE specifications."


# MIB Managed Objects in the order of their OIDs

_CpeExtMIBNotifs_ObjectIdentity = ObjectIdentity
cpeExtMIBNotifs = _CpeExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 0)
)
_CpeExtMIBObjects_ObjectIdentity = ObjectIdentity
cpeExtMIBObjects = _CpeExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1)
)
_CpeExtDefaultAllocation_Type = Unsigned32
_CpeExtDefaultAllocation_Object = MibScalar
cpeExtDefaultAllocation = _CpeExtDefaultAllocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 1),
    _CpeExtDefaultAllocation_Type()
)
cpeExtDefaultAllocation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtDefaultAllocation.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtDefaultAllocation.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtDefaultAllocation.setDescription("This object indicates the default inline power allocation per port. This is a global configuration parameter that applies to all inline power capable ports in the system. The system must consider this object as well as the per port configuration object, cpeExtPsePortPwrMax, when determining how much power to allocate to a port. The system will use the lower of the two numbers.")
_CpeExtPsePortTable_Object = MibTable
cpeExtPsePortTable = _CpeExtPsePortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2)
)
if mibBuilder.loadTexts:
    cpeExtPsePortTable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortTable.setReference("RFC3621")
if mibBuilder.loadTexts:
    cpeExtPsePortTable.setDescription("This table extends the POWER-ETHERNET-MIB pethPsePortTable for power Ethernet ports on a Powered Sourcing Equipment (PSE) device.")
_CpeExtPsePortEntry_Object = MibTableRow
cpeExtPsePortEntry = _CpeExtPsePortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cpeExtPsePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortEntry.setDescription("A cpeExtPsePortEntry extends a corresponding pethPsePortTable entry. This entry displays and controls more characteristics of a power Ethernet port on a PSE device.")


class _CpeExtPsePortEnable_Type(Integer32):
    """Custom type cpeExtPsePortEnable based on Integer32"""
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
        *(("auto", 1),
          ("static", 2),
          ("limit", 3),
          ("disable", 4))
    )


_CpeExtPsePortEnable_Type.__name__ = "Integer32"
_CpeExtPsePortEnable_Object = MibTableColumn
cpeExtPsePortEnable = _CpeExtPsePortEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 1),
    _CpeExtPsePortEnable_Type()
)
cpeExtPsePortEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPsePortEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortEnable.setDescription("This object is an extension of the pethPsePortAdminEnable object from RFC3621. It allows the user to be more specific when enabling the PSE functions. The states, 'auto', 'static' and 'limit' correspond to a value of 'true' for the pethPsePortAdminEnable object. The state 'disable' corresponds to a value of 'false' for the pethPsePortAdminEnable object. Setting this value to 'auto' enables Powered Device discovery on the interface and the amount of power allocated depends on the Powered Device discovered. If pethPsePortAdminEnable was 'false' prior to this set operation, then it will become 'true'. Setting this value to 'static' will also enable Powered Device discovery. However, this is different from 'auto' in that the amount of power is pre-allocated based on the configuration on the Power Sourcing Equipment. If pethPsePortAdminEnable was 'false' prior to this set operation, then it will become 'true'. Setting this value to 'limit' enables Powered Device discovery on the interface. The amount of power allocated depends on the Powered Device discovered and the value of cpeExtPsePortPwrMax. The lower value will be used. If pethPsePortAdminEnable was 'false' prior to this set operation, then it will become 'true'. Setting this value to 'disable' disables the PSE functions. The pethPsePortAdminEnable object will adopt the value of 'false' if it was 'true' prior to this set operation. When setting the pethPsePortAdminEnable object to 'false' this object cpeExtPsePortEnable will adopt the value of 'disable'. If cpeExtPsePortPolicingCapable of the PSE port, or cpeExtMainPsePwrMonitorCapable of the PSE port's main group, has the value of 'false', this object can only be set to 'auto', 'static' or 'disable'. Otherwise, this object can be set to 'auto', 'static', 'limit' or 'disable'.")


class _CpeExtPsePortDiscoverMode_Type(Integer32):
    """Custom type cpeExtPsePortDiscoverMode based on Integer32"""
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
        *(("unknown", 1),
          ("off", 2),
          ("ieee", 3),
          ("cisco", 4),
          ("ieeeAndCisco", 5))
    )


_CpeExtPsePortDiscoverMode_Type.__name__ = "Integer32"
_CpeExtPsePortDiscoverMode_Object = MibTableColumn
cpeExtPsePortDiscoverMode = _CpeExtPsePortDiscoverMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 2),
    _CpeExtPsePortDiscoverMode_Type()
)
cpeExtPsePortDiscoverMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortDiscoverMode.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortDiscoverMode.setDescription("This object indicates the discover mode used by the system to discover the PD. A value of 'unknown' indicates that the discover mode on the interface is unknown. A value of 'off' indicates that discovery is disabled on the interface. A value of 'ieee' indicates that the discover mode on the interface is IEEE based. A value of 'cisco' indicates that the discover mode on the interface is Cisco based. A value of 'ieeeAndCisco' indicates that the discover mode on the interface is both IEEE and Cisco based.")
_CpeExtPsePortDeviceDetected_Type = TruthValue
_CpeExtPsePortDeviceDetected_Object = MibTableColumn
cpeExtPsePortDeviceDetected = _CpeExtPsePortDeviceDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 3),
    _CpeExtPsePortDeviceDetected_Type()
)
cpeExtPsePortDeviceDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortDeviceDetected.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortDeviceDetected.setDescription("This object indicates if a Powered Device (PD) has been detected on the interface. A value of 'true' indicates that a PD has been detected on the interface. A value of 'false' indicates that no PD has been detected on the interface.")
_CpeExtPsePortIeeePd_Type = TruthValue
_CpeExtPsePortIeeePd_Object = MibTableColumn
cpeExtPsePortIeeePd = _CpeExtPsePortIeeePd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 4),
    _CpeExtPsePortIeeePd_Type()
)
cpeExtPsePortIeeePd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortIeeePd.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortIeeePd.setDescription("This object indicates whether the Powered Device attached to the interface is an IEEE compliant Powered Device or not. A value of 'true' indicates the attached Powered Device is an IEEE compliant Powered Device. A value of 'false' indicates the attached Powered Device is not an IEEE compliant Powered Device. This also means that the value of the corresponding object from the pethPsePortTable, pethPsePortPowerClassifications is irrelevant.")


class _CpeExtPsePortAdditionalStatus_Type(Bits):
    """Custom type cpeExtPsePortAdditionalStatus based on Bits"""
    namedValues = NamedValues(
        *(("deny", 0),
          ("overdraw", 1),
          ("overdrawLog", 2))
    )

_CpeExtPsePortAdditionalStatus_Type.__name__ = "Bits"
_CpeExtPsePortAdditionalStatus_Object = MibTableColumn
cpeExtPsePortAdditionalStatus = _CpeExtPsePortAdditionalStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 5),
    _CpeExtPsePortAdditionalStatus_Type()
)
cpeExtPsePortAdditionalStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortAdditionalStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortAdditionalStatus.setDescription("This object is an extension of the pethPsePortDetectionStatus object from RFC3621 and provides additional status information. deny: When set, the PD attached to the interface is being denied power due to insufficient power resources on the Power Sourcing Equipment. overdraw: When set, the PD attached to the interface is being denied power because the PD is trying to consume more power than it has been configured to consume. overdrawLog: When set, the PD attached to the interface is trying to consume more power than it has been configured to consume, but is not being denied power.")
_CpeExtPsePortPwrMax_Type = Unsigned32
_CpeExtPsePortPwrMax_Object = MibTableColumn
cpeExtPsePortPwrMax = _CpeExtPsePortPwrMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 6),
    _CpeExtPsePortPwrMax_Type()
)
cpeExtPsePortPwrMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrMax.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrMax.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrMax.setDescription("This indicates the maximum amount of power that the PSE will make available to the PD connected to this interface.")
_CpeExtPsePortPwrAllocated_Type = Unsigned32
_CpeExtPsePortPwrAllocated_Object = MibTableColumn
cpeExtPsePortPwrAllocated = _CpeExtPsePortPwrAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 7),
    _CpeExtPsePortPwrAllocated_Type()
)
cpeExtPsePortPwrAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrAllocated.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrAllocated.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrAllocated.setDescription("This object indicates the amount of power allocated from the PSE for the PD.")
_CpeExtPsePortPwrAvailable_Type = Unsigned32
_CpeExtPsePortPwrAvailable_Object = MibTableColumn
cpeExtPsePortPwrAvailable = _CpeExtPsePortPwrAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 8),
    _CpeExtPsePortPwrAvailable_Type()
)
cpeExtPsePortPwrAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrAvailable.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrAvailable.setDescription("This object indicates the amount of power available for the PD to use. This value may differ from the value cpeExtPsePortPwrAllocated due to the efficiency issues of delivering the power from the PSE to the PD. When sufficient power is available to power a PD, this value should be equal to the lower of the two objects, cpeExtDefaultAllocation and cpeExtPsePortPwrMax.")
_CpeExtPsePortPwrConsumption_Type = Unsigned32
_CpeExtPsePortPwrConsumption_Object = MibTableColumn
cpeExtPsePortPwrConsumption = _CpeExtPsePortPwrConsumption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 9),
    _CpeExtPsePortPwrConsumption_Type()
)
cpeExtPsePortPwrConsumption.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrConsumption.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrConsumption.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrConsumption.setDescription("This indicates the actual power consumption of the PD connected to this interface. It may not necessarily be equal to the value of cpeExtPsePortPwrAvailable.")
_CpeExtPsePortMaxPwrDrawn_Type = Unsigned32
_CpeExtPsePortMaxPwrDrawn_Object = MibTableColumn
cpeExtPsePortMaxPwrDrawn = _CpeExtPsePortMaxPwrDrawn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 10),
    _CpeExtPsePortMaxPwrDrawn_Type()
)
cpeExtPsePortMaxPwrDrawn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortMaxPwrDrawn.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortMaxPwrDrawn.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortMaxPwrDrawn.setDescription("This indicates the maximum amount of power drawn by the PD connected to this interface, since it was powered on.")
_CpeExtPsePortEntPhyIndex_Type = EntPhysicalIndexOrZero
_CpeExtPsePortEntPhyIndex_Object = MibTableColumn
cpeExtPsePortEntPhyIndex = _CpeExtPsePortEntPhyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 11),
    _CpeExtPsePortEntPhyIndex_Type()
)
cpeExtPsePortEntPhyIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortEntPhyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortEntPhyIndex.setReference("RFC 2737, entPhysicalIndex.")
if mibBuilder.loadTexts:
    cpeExtPsePortEntPhyIndex.setDescription("The entPhysicalIndex value that uniquely identifies the PSE port. If the PSE port does not have a corresponding physical entry in entPhysicalTable or if the entPhysicalTable is not supported by the management system, this object has the value of zero.")
_CpeExtPsePortPolicingCapable_Type = TruthValue
_CpeExtPsePortPolicingCapable_Object = MibTableColumn
cpeExtPsePortPolicingCapable = _CpeExtPsePortPolicingCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 12),
    _CpeExtPsePortPolicingCapable_Type()
)
cpeExtPsePortPolicingCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortPolicingCapable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPolicingCapable.setDescription("This object indicates whether the PSE port hardware is capable of policing the port for proper power consumption based on the allocated value.")


class _CpeExtPsePortPolicingEnable_Type(Integer32):
    """Custom type cpeExtPsePortPolicingEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2))
    )


_CpeExtPsePortPolicingEnable_Type.__name__ = "Integer32"
_CpeExtPsePortPolicingEnable_Object = MibTableColumn
cpeExtPsePortPolicingEnable = _CpeExtPsePortPolicingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 13),
    _CpeExtPsePortPolicingEnable_Type()
)
cpeExtPsePortPolicingEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPsePortPolicingEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPolicingEnable.setDescription("This object allows the user to turn on or turn off the power policing of the PSE port. If the instance value of cpeExtPsePortPolicingCapable is 'TRUE', the user is allowed to set this object to 'on' or 'off'. Otherwise, this object is read-only and always has the value of 'off'.")


class _CpeExtPsePortPolicingAction_Type(Integer32):
    """Custom type cpeExtPsePortPolicingAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("deny", 1),
          ("logOnly", 2))
    )


_CpeExtPsePortPolicingAction_Type.__name__ = "Integer32"
_CpeExtPsePortPolicingAction_Object = MibTableColumn
cpeExtPsePortPolicingAction = _CpeExtPsePortPolicingAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 14),
    _CpeExtPsePortPolicingAction_Type()
)
cpeExtPsePortPolicingAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPsePortPolicingAction.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPolicingAction.setDescription("This object specifies the power policing action that the device will take on this PSE port when the real-time power consumption exceeds its max power allocation if the value of cpeExtPsePortPolicingEnable is 'on'. 'deny' - the device will deny the power to the PSE port 'logOnly' - the device will not deny the power to the PSE port")
_CpeExtPsePortPwrManAlloc_Type = Unsigned32
_CpeExtPsePortPwrManAlloc_Object = MibTableColumn
cpeExtPsePortPwrManAlloc = _CpeExtPsePortPwrManAlloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 15),
    _CpeExtPsePortPwrManAlloc_Type()
)
cpeExtPsePortPwrManAlloc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrManAlloc.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrManAlloc.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrManAlloc.setDescription("This object specifies the manual power allocation that the PSE will allocate to the PD connected to this interface regardless of the amount requested via CDP or IEEE. Setting this object value to zero disables the manual power allocation. Warning: Misconfiguring this manual power allocation may cause damage to the system and void the warranty. Take precautions not to oversubscribe the power supply.")


class _CpeExtPsePortCapabilities_Type(Bits):
    """Custom type cpeExtPsePortCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("policing", 0),
          ("poePlus", 1))
    )

_CpeExtPsePortCapabilities_Type.__name__ = "Bits"
_CpeExtPsePortCapabilities_Object = MibTableColumn
cpeExtPsePortCapabilities = _CpeExtPsePortCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 2, 1, 16),
    _CpeExtPsePortCapabilities_Type()
)
cpeExtPsePortCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortCapabilities.setDescription("This object indicates the PSE functionality that this port supports. If the 'policing' BIT is set, then this PSE port is capable of policing the port for proper power consumption based on the allocated value. If the 'poePlus' BIT is set, then this PSE port supports PoE Plus functions.")
_CpeExtMainPseTable_Object = MibTable
cpeExtMainPseTable = _CpeExtMainPseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3)
)
if mibBuilder.loadTexts:
    cpeExtMainPseTable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseTable.setReference("RFC3621, pethMainPseTable")
if mibBuilder.loadTexts:
    cpeExtMainPseTable.setDescription("This table contains the additional information for the main PSE group in pethMainPseTable.")
_CpeExtMainPseEntry_Object = MibTableRow
cpeExtMainPseEntry = _CpeExtMainPseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3, 1)
)
cpeExtMainPseEntry.setIndexNames(
    (0, "POWER-ETHERNET-MIB", "pethMainPseGroupIndex"),
)
if mibBuilder.loadTexts:
    cpeExtMainPseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseEntry.setReference("RFC3621, pethMainPseTable")
if mibBuilder.loadTexts:
    cpeExtMainPseEntry.setDescription("A cpeExtMainPseEntry contains information about a particular pethMainPseGroupIndex. An entry is created by the agent when a main PSE group is added to the pethMainPseTable. An entry is deleted by the agent when a main PSE group is removed from the pethMainPseTable.")
_CpeExtMainPseEntPhyIndex_Type = EntPhysicalIndexOrZero
_CpeExtMainPseEntPhyIndex_Object = MibTableColumn
cpeExtMainPseEntPhyIndex = _CpeExtMainPseEntPhyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3, 1, 1),
    _CpeExtMainPseEntPhyIndex_Type()
)
cpeExtMainPseEntPhyIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtMainPseEntPhyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseEntPhyIndex.setReference("RFC 2737, entPhysicalIndex.")
if mibBuilder.loadTexts:
    cpeExtMainPseEntPhyIndex.setDescription("The entPhysicalIndex value that uniquely identifies the main PSE group. If the main PSE group does not have a corresponding physical entry in entPhysicalTable or if the entPhysicalTable is not supported by the management system, then this object has the value of zero.")
_CpeExtMainPseDescr_Type = SnmpAdminString
_CpeExtMainPseDescr_Object = MibTableColumn
cpeExtMainPseDescr = _CpeExtMainPseDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3, 1, 2),
    _CpeExtMainPseDescr_Type()
)
cpeExtMainPseDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtMainPseDescr.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseDescr.setDescription("A textual string containing information about the Power Source Equipment (PSE) group.")
_CpeExtMainPsePwrMonitorCapable_Type = TruthValue
_CpeExtMainPsePwrMonitorCapable_Object = MibTableColumn
cpeExtMainPsePwrMonitorCapable = _CpeExtMainPsePwrMonitorCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3, 1, 3),
    _CpeExtMainPsePwrMonitorCapable_Type()
)
cpeExtMainPsePwrMonitorCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtMainPsePwrMonitorCapable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPsePwrMonitorCapable.setDescription("This object indicates if the given group is capable of monitoring the power consumption of the interfaces that belong to the group. The value 'true' means that the group is capable. The value 'false' means that the group in not capable.")
_CpeExtMainPseUsedPower_Type = Unsigned32
_CpeExtMainPseUsedPower_Object = MibTableColumn
cpeExtMainPseUsedPower = _CpeExtMainPseUsedPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3, 1, 4),
    _CpeExtMainPseUsedPower_Type()
)
cpeExtMainPseUsedPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtMainPseUsedPower.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseUsedPower.setUnits("miliwatts")
if mibBuilder.loadTexts:
    cpeExtMainPseUsedPower.setDescription("This object indicates used power expressed in miliwatts.")
_CpeExtMainPseRemainingPower_Type = Unsigned32
_CpeExtMainPseRemainingPower_Object = MibTableColumn
cpeExtMainPseRemainingPower = _CpeExtMainPseRemainingPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 3, 1, 5),
    _CpeExtMainPseRemainingPower_Type()
)
cpeExtMainPseRemainingPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtMainPseRemainingPower.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseRemainingPower.setUnits("miliwatts")
if mibBuilder.loadTexts:
    cpeExtMainPseRemainingPower.setDescription("This object indicates remaining power expressed in miliwatts, this parameter is calculated as pethMainPsePower minus cpeExtMainPseUsedPower.")
_CpeExtPdStatistics_ObjectIdentity = ObjectIdentity
cpeExtPdStatistics = _CpeExtPdStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 4)
)
_CpeExtPdStatsTotalDevices_Type = Unsigned32
_CpeExtPdStatsTotalDevices_Object = MibScalar
cpeExtPdStatsTotalDevices = _CpeExtPdStatsTotalDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 4, 1),
    _CpeExtPdStatsTotalDevices_Type()
)
cpeExtPdStatsTotalDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPdStatsTotalDevices.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPdStatsTotalDevices.setReference("IEEE Std 802.3af Section 30.9.1.1.6 aPSEPowerClassification")
if mibBuilder.loadTexts:
    cpeExtPdStatsTotalDevices.setDescription("This object indicates the total number of the powered devices with any power classifications in the system. Classification is a way to tag different terminals on the Power over LAN network according to their power consumption. Devices such as IP telephones, WLAN access points and others, will be classified according to their power requirements.")
_CpeExtPdStatsTable_Object = MibTable
cpeExtPdStatsTable = _CpeExtPdStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cpeExtPdStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPdStatsTable.setReference("IEEE Std 802.3af Section 30.9.1.1.6 aPSEPowerClassification")
if mibBuilder.loadTexts:
    cpeExtPdStatsTable.setDescription("This table contains the statistics information of the powered devices fallen into different power classifications in the system.")
_CpeExtPdStatsEntry_Object = MibTableRow
cpeExtPdStatsEntry = _CpeExtPdStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 4, 2, 1)
)
cpeExtPdStatsEntry.setIndexNames(
    (0, "CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsClass"),
)
if mibBuilder.loadTexts:
    cpeExtPdStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPdStatsEntry.setDescription("A cpeExtPdStatsEntry contains the statistics information about a particular power classification defined in cpeExtPdStatsIndex.")


class _CpeExtPdStatsClass_Type(Integer32):
    """Custom type cpeExtPdStatsClass based on Integer32"""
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
        *(("cisco", 1),
          ("class0", 2),
          ("class1", 3),
          ("class2", 4),
          ("class3", 5),
          ("class4", 6))
    )


_CpeExtPdStatsClass_Type.__name__ = "Integer32"
_CpeExtPdStatsClass_Object = MibTableColumn
cpeExtPdStatsClass = _CpeExtPdStatsClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 4, 2, 1, 1),
    _CpeExtPdStatsClass_Type()
)
cpeExtPdStatsClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpeExtPdStatsClass.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPdStatsClass.setReference("IEEE Std 802.3af Section 30.9.1.1.6 aPSEPowerClassification")
if mibBuilder.loadTexts:
    cpeExtPdStatsClass.setDescription("The power classification as the index for the statistics information for powered devices. A value of 'cisco' indicates that the powered devices are CISCO proprietary and their power classification does not fall into any class in IEEE specifications. A value of 'class0' indicates that the power classification of the powered devices falls into class 0 in IEEE specifications. A value of 'class1' indicates that the power classification of the powered devices falls into class 1 in IEEE specifications. A value of 'class2' indicates that the power classification of the powered devices falls into class 2 in IEEE specifications. A value of 'class3' indicates that the power classification of the powered devices falls into class 3 in IEEE specifications. A value of 'class4' indicates that the power classification of the powered devices falls into class 4 in IEEE specifications.")
_CpeExtPdStatsDeviceCount_Type = Unsigned32
_CpeExtPdStatsDeviceCount_Object = MibTableColumn
cpeExtPdStatsDeviceCount = _CpeExtPdStatsDeviceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 4, 2, 1, 2),
    _CpeExtPdStatsDeviceCount_Type()
)
cpeExtPdStatsDeviceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPdStatsDeviceCount.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPdStatsDeviceCount.setDescription("This object indicates the count of the powered devices whose power classification falls into a specific value of cpeExtPdStatsIndex.")
_CpeExtPolicingNotifEnable_Type = TruthValue
_CpeExtPolicingNotifEnable_Object = MibScalar
cpeExtPolicingNotifEnable = _CpeExtPolicingNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 5),
    _CpeExtPolicingNotifEnable_Type()
)
cpeExtPolicingNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPolicingNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPolicingNotifEnable.setDescription("This object is used to enable/disable the the cpeExtPolicingNotif notification.")
_CpeExtPowerPriorityEnable_Type = TruthValue
_CpeExtPowerPriorityEnable_Object = MibScalar
cpeExtPowerPriorityEnable = _CpeExtPowerPriorityEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 6),
    _CpeExtPowerPriorityEnable_Type()
)
cpeExtPowerPriorityEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpeExtPowerPriorityEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPowerPriorityEnable.setDescription("This object is the global control of the power priority feature on the device. 'true' indicates that the power priority feature is globally enabled. 'false' indicates that the power priority feature is globally disabled.")
_CpeExtPsePortLldpTable_Object = MibTable
cpeExtPsePortLldpTable = _CpeExtPsePortLldpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7)
)
if mibBuilder.loadTexts:
    cpeExtPsePortLldpTable.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpTable.setDescription("A table provides the Link Layer Discovery Protocol (LLDP) based Data Link Layer (DLL) power classification characteristics of PSE ports and PDs attached to them.")
_CpeExtPsePortLldpEntry_Object = MibTableRow
cpeExtPsePortLldpEntry = _CpeExtPsePortLldpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1)
)
cpeExtPsePortLldpEntry.setIndexNames(
    (0, "POWER-ETHERNET-MIB", "pethPsePortGroupIndex"),
    (0, "POWER-ETHERNET-MIB", "pethPsePortIndex"),
)
if mibBuilder.loadTexts:
    cpeExtPsePortLldpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpEntry.setDescription("A cpeExtPsePortLldpEntry entry contains the LLDP based 802.3at DLL power classification characteristics for a particular PSE and the PD attached to it. A PSE has its entry here when all of the following conditions are satisfied: - The LLDP power classification is globally enabled. - It has a PD attached. - LLDP is the operational power negotiation protocol between the PSE and the PD attached.")
_CpeExtPsePortLldpPwrType_Type = CpeExtLldpPwrType
_CpeExtPsePortLldpPwrType_Object = MibTableColumn
cpeExtPsePortLldpPwrType = _CpeExtPsePortLldpPwrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 1),
    _CpeExtPsePortLldpPwrType_Type()
)
cpeExtPsePortLldpPwrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrType.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrType.setDescription("The DTE Power via MDI type of the local system (PSE).")
_CpeExtPsePortLldpPdPwrType_Type = CpeExtLldpPwrType
_CpeExtPsePortLldpPdPwrType_Object = MibTableColumn
cpeExtPsePortLldpPdPwrType = _CpeExtPsePortLldpPdPwrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 2),
    _CpeExtPsePortLldpPdPwrType_Type()
)
cpeExtPsePortLldpPdPwrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrType.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrType.setDescription("The DTE Power via MDI type of the remote system (PD).")
_CpeExtPsePortLldpPwrSrc_Type = CpeExtLldpPwrSrc
_CpeExtPsePortLldpPwrSrc_Object = MibTableColumn
cpeExtPsePortLldpPwrSrc = _CpeExtPsePortLldpPwrSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 3),
    _CpeExtPsePortLldpPwrSrc_Type()
)
cpeExtPsePortLldpPwrSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrSrc.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrSrc.setDescription("The power source of the local system (PSE).")
_CpeExtPsePortLldpPdPwrSrc_Type = CpeExtLldpPwrSrc
_CpeExtPsePortLldpPdPwrSrc_Object = MibTableColumn
cpeExtPsePortLldpPdPwrSrc = _CpeExtPsePortLldpPdPwrSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 4),
    _CpeExtPsePortLldpPdPwrSrc_Type()
)
cpeExtPsePortLldpPdPwrSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrSrc.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrSrc.setDescription("The power source of the remote system (PD).")
_CpeExtPsePortLldpPwrPriority_Type = CpeExtPwrPriority
_CpeExtPsePortLldpPwrPriority_Object = MibTableColumn
cpeExtPsePortLldpPwrPriority = _CpeExtPsePortLldpPwrPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 5),
    _CpeExtPsePortLldpPwrPriority_Type()
)
cpeExtPsePortLldpPwrPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrPriority.setDescription("The power priority of the local system (PSE).")
_CpeExtPsePortLldpPdPwrPriority_Type = CpeExtPwrPriority
_CpeExtPsePortLldpPdPwrPriority_Object = MibTableColumn
cpeExtPsePortLldpPdPwrPriority = _CpeExtPsePortLldpPdPwrPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 6),
    _CpeExtPsePortLldpPdPwrPriority_Type()
)
cpeExtPsePortLldpPdPwrPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrPriority.setDescription("The power priority of the remote system (PD).")
_CpeExtPsePortLldpPwrReq_Type = Unsigned32
_CpeExtPsePortLldpPwrReq_Object = MibTableColumn
cpeExtPsePortLldpPwrReq = _CpeExtPsePortLldpPwrReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 7),
    _CpeExtPsePortLldpPwrReq_Type()
)
cpeExtPsePortLldpPwrReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrReq.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrReq.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrReq.setDescription("The requested PD power value that the local system (PSE) mirrors back to the remote system (PD).")
_CpeExtPsePortLldpPdPwrReq_Type = Unsigned32
_CpeExtPsePortLldpPdPwrReq_Object = MibTableColumn
cpeExtPsePortLldpPdPwrReq = _CpeExtPsePortLldpPdPwrReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 8),
    _CpeExtPsePortLldpPdPwrReq_Type()
)
cpeExtPsePortLldpPdPwrReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrReq.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrReq.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrReq.setDescription("The PD requested power value received from the remote system (PD).")
_CpeExtPsePortLldpPwrAlloc_Type = Unsigned32
_CpeExtPsePortLldpPwrAlloc_Object = MibTableColumn
cpeExtPsePortLldpPwrAlloc = _CpeExtPsePortLldpPwrAlloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 9),
    _CpeExtPsePortLldpPwrAlloc_Type()
)
cpeExtPsePortLldpPwrAlloc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrAlloc.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrAlloc.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrAlloc.setDescription("The PSE allocated power value for the remote system (PD).")
_CpeExtPsePortLldpPdPwrAlloc_Type = Unsigned32
_CpeExtPsePortLldpPdPwrAlloc_Object = MibTableColumn
cpeExtPsePortLldpPdPwrAlloc = _CpeExtPsePortLldpPdPwrAlloc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 10),
    _CpeExtPsePortLldpPdPwrAlloc_Type()
)
cpeExtPsePortLldpPdPwrAlloc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrAlloc.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrAlloc.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrAlloc.setDescription("The PSE allocated power value received from the remote system (PD).")
_CpeExtPsePortLldpPwrClass_Type = CpeExtLldpPwrClassOrZero
_CpeExtPsePortLldpPwrClass_Object = MibTableColumn
cpeExtPsePortLldpPwrClass = _CpeExtPsePortLldpPwrClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 11),
    _CpeExtPsePortLldpPwrClass_Type()
)
cpeExtPsePortLldpPwrClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrClass.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrClass.setReference("IEEE Std 802.3af Section 30.9.1.1.6 aPSEPowerClassification")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPwrClass.setDescription("The PSE power classification sent to the remote PD via MDI TLV in LLDP Protocol.")
_CpeExtPsePortLldpPdPwrClass_Type = CpeExtLldpPwrClassOrZero
_CpeExtPsePortLldpPdPwrClass_Object = MibTableColumn
cpeExtPsePortLldpPdPwrClass = _CpeExtPsePortLldpPdPwrClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 12),
    _CpeExtPsePortLldpPdPwrClass_Type()
)
cpeExtPsePortLldpPdPwrClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrClass.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrClass.setReference("IEEE Std 802.3af Section 30.9.1.1.6 aPSEPowerClassification")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrClass.setDescription("This power classification received from the remote system (PD).")


class _CpeExtPsePortLldpPdPwrSupport_Type(Bits):
    """Custom type cpeExtPsePortLldpPdPwrSupport based on Bits"""
    namedValues = NamedValues(
        *(("portClass", 0),
          ("pseMdiPwrSupport", 1),
          ("pseMdiPwrState", 2),
          ("psePairCtrlAbility", 3))
    )

_CpeExtPsePortLldpPdPwrSupport_Type.__name__ = "Bits"
_CpeExtPsePortLldpPdPwrSupport_Object = MibTableColumn
cpeExtPsePortLldpPdPwrSupport = _CpeExtPsePortLldpPdPwrSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 13),
    _CpeExtPsePortLldpPdPwrSupport_Type()
)
cpeExtPsePortLldpPdPwrSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrSupport.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrSupport.setDescription("This object indicates the power support mode received from the remote PD via MDI TLV in LLDP protocol. 'portClass' - This bit is set if the port is operating as PSE. Otherwise, it is operating as PD. 'pseMdiPwrSupport' - This bit is set if power is supported in MDI TLV. 'pseMdiPwrState' - This bit is set if power is enabled. 'psePairCtrlAbility' - This bit is set if pair selection can be controlled.")


class _CpeExtPsePortLldpPdPwrPairsOrZero_Type(Integer32):
    """Custom type cpeExtPsePortLldpPdPwrPairsOrZero based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("signal", 1),
          ("spare", 2))
    )


_CpeExtPsePortLldpPdPwrPairsOrZero_Type.__name__ = "Integer32"
_CpeExtPsePortLldpPdPwrPairsOrZero_Object = MibTableColumn
cpeExtPsePortLldpPdPwrPairsOrZero = _CpeExtPsePortLldpPdPwrPairsOrZero_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 1, 7, 1, 14),
    _CpeExtPsePortLldpPdPwrPairsOrZero_Type()
)
cpeExtPsePortLldpPdPwrPairsOrZero.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrPairsOrZero.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPdPwrPairsOrZero.setDescription("This object indicates the pinout pairs in use received from the remote PD via MDI TLV in LLDP Protocol. 'unknown' - information is not available 'signal' - the signal pairs are in use. 'spare' - the spare pairs are in use.")
_CpeExtMIBConformance_ObjectIdentity = ObjectIdentity
cpeExtMIBConformance = _CpeExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2)
)
_CpeExtMIBCompliances_ObjectIdentity = ObjectIdentity
cpeExtMIBCompliances = _CpeExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1)
)
_CpeExtMIBGroups_ObjectIdentity = ObjectIdentity
cpeExtMIBGroups = _CpeExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2)
)
pethPsePortEntry.registerAugmentions(
    ("CISCO-POWER-ETHERNET-EXT-MIB",
     "cpeExtPsePortEntry")
)
cpeExtPsePortEntry.setIndexNames(*pethPsePortEntry.getIndexNames())

# Managed Objects groups

cpeExtPsePortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 1)
)
cpeExtPsePortGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortEnable"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortDiscoverMode"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortDeviceDetected"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortIeeePd"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortAdditionalStatus"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrMax"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrAllocated"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrAvailable"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrConsumption"))
)
if mibBuilder.loadTexts:
    cpeExtPsePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortGroup.setDescription("This group provides information and configuration objects in addition to those provided in the POWER-ETHERNET-MIB (RFC3621).")

cpeExtPsePortGlobalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 2)
)
cpeExtPsePortGlobalConfigGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtDefaultAllocation")
)
if mibBuilder.loadTexts:
    cpeExtPsePortGlobalConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortGlobalConfigGroup.setDescription("This is a collection of objects which provide global configuration of the PSE interfaces.")

cpeExtPsePortPwrMonitorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 3)
)
cpeExtPsePortPwrMonitorGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortMaxPwrDrawn")
)
if mibBuilder.loadTexts:
    cpeExtPsePortPwrMonitorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortPwrMonitorGroup.setDescription("This is a collection of objects which provide power monitoring on PD's connected to the PSE interfaces.")

cpeExtMainPseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 4)
)
cpeExtMainPseGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseEntPhyIndex"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseDescr"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPsePwrMonitorCapable"))
)
if mibBuilder.loadTexts:
    cpeExtMainPseGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cpeExtMainPseGroup.setDescription("This is a collection of objects which provide additional information for the PSE group. cpeExtMainPseGroup object is superseded by cpeExtMainPseGroup2, and cpeExtPseGrpPwrGroup.")

cpeExtPortEntityIndexGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 5)
)
cpeExtPortEntityIndexGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortEntPhyIndex")
)
if mibBuilder.loadTexts:
    cpeExtPortEntityIndexGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPortEntityIndexGroup.setDescription("This is a collection of objects which provide entity physical index information for PSE port.")

cpeExtPortPolicingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 6)
)
cpeExtPortPolicingGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPolicingCapable"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPolicingEnable"))
)
if mibBuilder.loadTexts:
    cpeExtPortPolicingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPortPolicingGroup.setDescription("This is a collection of objects which provide the hardware power consumption policing information for PSE port.")

cpeExtPdStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 7)
)
cpeExtPdStatsGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsTotalDevices"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsDeviceCount"))
)
if mibBuilder.loadTexts:
    cpeExtPdStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPdStatsGroup.setDescription("This is a collection of objects which provide the statistics information for powered devices.")

cpeExtMainPseGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 8)
)
cpeExtMainPseGroup2.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseEntPhyIndex"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseDescr"))
)
if mibBuilder.loadTexts:
    cpeExtMainPseGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtMainPseGroup2.setDescription("This is a collection of objects which provide additional information to identify the PSE group.")

cpeExtPseGrpPwrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 9)
)
cpeExtPseGrpPwrGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPsePwrMonitorCapable")
)
if mibBuilder.loadTexts:
    cpeExtPseGrpPwrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPseGrpPwrGroup.setDescription("This is a collection of objects which provide power monitoring information for the PSE group.")

cpeExtPortPolicingActionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 10)
)
cpeExtPortPolicingActionGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPolicingAction")
)
if mibBuilder.loadTexts:
    cpeExtPortPolicingActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPortPolicingActionGroup.setDescription("This is a collection of objects which provide control of the power policing action of the PSE port.")

cpeExtPortPwrManAllocGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 11)
)
cpeExtPortPwrManAllocGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrManAlloc")
)
if mibBuilder.loadTexts:
    cpeExtPortPwrManAllocGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPortPwrManAllocGroup.setDescription("This is a collection of objects which provide manual power allocation for the PSE port.")

cpeExtPolicingNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 12)
)
cpeExtPolicingNotifEnableGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifEnable")
)
if mibBuilder.loadTexts:
    cpeExtPolicingNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPolicingNotifEnableGroup.setDescription("A collection of object that provides control over power consumption policing status notification.")

cpeExtPowerPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 14)
)
cpeExtPowerPriorityGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPowerPriorityEnable")
)
if mibBuilder.loadTexts:
    cpeExtPowerPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPowerPriorityGroup.setDescription("A collection of objects which provides global control of power priority feature.")

cpeExtPsePortLldpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 15)
)
cpeExtPsePortLldpGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPwrType"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrType"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPwrSrc"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrSrc"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPwrPriority"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrPriority"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPwrReq"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrReq"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPwrAlloc"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrAlloc"))
)
if mibBuilder.loadTexts:
    cpeExtPsePortLldpGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpGroup.setDescription("A collection of objects which provides the information about the LLDP based Data Link Layer power classification characteristics of power Ethernet PSE ports.")

cpeExtPsePortCapabilitiesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 16)
)
cpeExtPsePortCapabilitiesGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortCapabilities")
)
if mibBuilder.loadTexts:
    cpeExtPsePortCapabilitiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortCapabilitiesGroup.setDescription("A collection of objects which provides PSE port capabilities.")

cpeExtPsePortLldpPowerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 17)
)
cpeExtPsePortLldpPowerGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPwrClass"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrClass"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrSupport"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPdPwrPairsOrZero"))
)
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPowerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPsePortLldpPowerGroup.setDescription("A collection of objects which provide Power information via MDI TLV in LLDP Protocol.")

cpeExtPseInfoPwrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 18)
)
cpeExtPseInfoPwrGroup.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseUsedPower"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseRemainingPower"))
)
if mibBuilder.loadTexts:
    cpeExtPseInfoPwrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpeExtPseInfoPwrGroup.setDescription("This is a collection of objects which provide used and remaining power information for the PSE group.")


# Notification objects

cpeExtPolicingNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 0, 1)
)
cpeExtPolicingNotif.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPolicingAction"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortAdditionalStatus"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrAllocated"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortMaxPwrDrawn"))
)
if mibBuilder.loadTexts:
    cpeExtPolicingNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpeExtPolicingNotif.setDescription("This notification is generated when the 'overdraw' or 'overdrawLog' bit in value of cpeExtPsePortAdditionalStatus is set or cleared.")


# Notifications groups

cpeExtPolicingNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 2, 13)
)
cpeExtPolicingNotifGroup.setObjects(
    ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotif")
)
if mibBuilder.loadTexts:
    cpeExtPolicingNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpeExtPolicingNotifGroup.setDescription("This is a collection of notifications related to power consumption policing information for PSE ports.")


# Agent capabilities


# Module compliance

cpeExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1, 1)
)
cpeExtMIBCompliance.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGlobalConfigGroup"))
)
if mibBuilder.loadTexts:
    cpeExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpeExtMIBCompliance.setDescription("The compliance statement for the CISCO-POWER-ETHERNET-EXT-MIB.")

cpeExtMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1, 2)
)
cpeExtMIBCompliance2.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGlobalConfigGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrMonitorGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseGroup"))
)
if mibBuilder.loadTexts:
    cpeExtMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpeExtMIBCompliance2.setDescription("The compliance statement for the CISCO-POWER-ETHERNET-EXT-MIB.")

cpeExtMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1, 3)
)
cpeExtMIBCompliance3.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGlobalConfigGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrMonitorGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseGroup2"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPseGrpPwrGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortEntityIndexGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingActionGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPwrManAllocGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifEnableGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifGroup"))
)
if mibBuilder.loadTexts:
    cpeExtMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpeExtMIBCompliance3.setDescription("The compliance statement for the CISCO-POWER-ETHERNET-EXT-MIB.")

cpeExtMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1, 4)
)
cpeExtMIBCompliance4.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGlobalConfigGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrMonitorGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseGroup2"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPseGrpPwrGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortEntityIndexGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingActionGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPwrManAllocGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifEnableGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPowerPriorityGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortCapabilitiesGroup"))
)
if mibBuilder.loadTexts:
    cpeExtMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpeExtMIBCompliance4.setDescription("The compliance statement for the CISCO-POWER-ETHERNET-EXT-MIB.")

cpeExtMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1, 5)
)
cpeExtMIBCompliance5.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGlobalConfigGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrMonitorGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseGroup2"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPseGrpPwrGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortEntityIndexGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingActionGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPwrManAllocGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifEnableGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPowerPriorityGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortCapabilitiesGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPowerGroup"))
)
if mibBuilder.loadTexts:
    cpeExtMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpeExtMIBCompliance5.setDescription("The compliance statement for the CISCO-POWER-ETHERNET-EXT-MIB.")

cpeExtMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 402, 2, 1, 6)
)
cpeExtMIBCompliance6.setObjects(
      *(("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortGlobalConfigGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortPwrMonitorGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtMainPseGroup2"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPseGrpPwrGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortEntityIndexGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPdStatsGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPolicingActionGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPortPwrManAllocGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifEnableGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPolicingNotifGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPowerPriorityGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortCapabilitiesGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPsePortLldpPowerGroup"),
        ("CISCO-POWER-ETHERNET-EXT-MIB", "cpeExtPseInfoPwrGroup"))
)
if mibBuilder.loadTexts:
    cpeExtMIBCompliance6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpeExtMIBCompliance6.setDescription("The compliance statement for the CISCO-POWER-ETHERNET-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-POWER-ETHERNET-EXT-MIB",
    **{"CpeExtLldpPwrType": CpeExtLldpPwrType,
       "CpeExtLldpPwrSrc": CpeExtLldpPwrSrc,
       "CpeExtPwrPriority": CpeExtPwrPriority,
       "CpeExtLldpPwrClassOrZero": CpeExtLldpPwrClassOrZero,
       "ciscoPowerEthernetExtMIB": ciscoPowerEthernetExtMIB,
       "cpeExtMIBNotifs": cpeExtMIBNotifs,
       "cpeExtPolicingNotif": cpeExtPolicingNotif,
       "cpeExtMIBObjects": cpeExtMIBObjects,
       "cpeExtDefaultAllocation": cpeExtDefaultAllocation,
       "cpeExtPsePortTable": cpeExtPsePortTable,
       "cpeExtPsePortEntry": cpeExtPsePortEntry,
       "cpeExtPsePortEnable": cpeExtPsePortEnable,
       "cpeExtPsePortDiscoverMode": cpeExtPsePortDiscoverMode,
       "cpeExtPsePortDeviceDetected": cpeExtPsePortDeviceDetected,
       "cpeExtPsePortIeeePd": cpeExtPsePortIeeePd,
       "cpeExtPsePortAdditionalStatus": cpeExtPsePortAdditionalStatus,
       "cpeExtPsePortPwrMax": cpeExtPsePortPwrMax,
       "cpeExtPsePortPwrAllocated": cpeExtPsePortPwrAllocated,
       "cpeExtPsePortPwrAvailable": cpeExtPsePortPwrAvailable,
       "cpeExtPsePortPwrConsumption": cpeExtPsePortPwrConsumption,
       "cpeExtPsePortMaxPwrDrawn": cpeExtPsePortMaxPwrDrawn,
       "cpeExtPsePortEntPhyIndex": cpeExtPsePortEntPhyIndex,
       "cpeExtPsePortPolicingCapable": cpeExtPsePortPolicingCapable,
       "cpeExtPsePortPolicingEnable": cpeExtPsePortPolicingEnable,
       "cpeExtPsePortPolicingAction": cpeExtPsePortPolicingAction,
       "cpeExtPsePortPwrManAlloc": cpeExtPsePortPwrManAlloc,
       "cpeExtPsePortCapabilities": cpeExtPsePortCapabilities,
       "cpeExtMainPseTable": cpeExtMainPseTable,
       "cpeExtMainPseEntry": cpeExtMainPseEntry,
       "cpeExtMainPseEntPhyIndex": cpeExtMainPseEntPhyIndex,
       "cpeExtMainPseDescr": cpeExtMainPseDescr,
       "cpeExtMainPsePwrMonitorCapable": cpeExtMainPsePwrMonitorCapable,
       "cpeExtMainPseUsedPower": cpeExtMainPseUsedPower,
       "cpeExtMainPseRemainingPower": cpeExtMainPseRemainingPower,
       "cpeExtPdStatistics": cpeExtPdStatistics,
       "cpeExtPdStatsTotalDevices": cpeExtPdStatsTotalDevices,
       "cpeExtPdStatsTable": cpeExtPdStatsTable,
       "cpeExtPdStatsEntry": cpeExtPdStatsEntry,
       "cpeExtPdStatsClass": cpeExtPdStatsClass,
       "cpeExtPdStatsDeviceCount": cpeExtPdStatsDeviceCount,
       "cpeExtPolicingNotifEnable": cpeExtPolicingNotifEnable,
       "cpeExtPowerPriorityEnable": cpeExtPowerPriorityEnable,
       "cpeExtPsePortLldpTable": cpeExtPsePortLldpTable,
       "cpeExtPsePortLldpEntry": cpeExtPsePortLldpEntry,
       "cpeExtPsePortLldpPwrType": cpeExtPsePortLldpPwrType,
       "cpeExtPsePortLldpPdPwrType": cpeExtPsePortLldpPdPwrType,
       "cpeExtPsePortLldpPwrSrc": cpeExtPsePortLldpPwrSrc,
       "cpeExtPsePortLldpPdPwrSrc": cpeExtPsePortLldpPdPwrSrc,
       "cpeExtPsePortLldpPwrPriority": cpeExtPsePortLldpPwrPriority,
       "cpeExtPsePortLldpPdPwrPriority": cpeExtPsePortLldpPdPwrPriority,
       "cpeExtPsePortLldpPwrReq": cpeExtPsePortLldpPwrReq,
       "cpeExtPsePortLldpPdPwrReq": cpeExtPsePortLldpPdPwrReq,
       "cpeExtPsePortLldpPwrAlloc": cpeExtPsePortLldpPwrAlloc,
       "cpeExtPsePortLldpPdPwrAlloc": cpeExtPsePortLldpPdPwrAlloc,
       "cpeExtPsePortLldpPwrClass": cpeExtPsePortLldpPwrClass,
       "cpeExtPsePortLldpPdPwrClass": cpeExtPsePortLldpPdPwrClass,
       "cpeExtPsePortLldpPdPwrSupport": cpeExtPsePortLldpPdPwrSupport,
       "cpeExtPsePortLldpPdPwrPairsOrZero": cpeExtPsePortLldpPdPwrPairsOrZero,
       "cpeExtMIBConformance": cpeExtMIBConformance,
       "cpeExtMIBCompliances": cpeExtMIBCompliances,
       "cpeExtMIBCompliance": cpeExtMIBCompliance,
       "cpeExtMIBCompliance2": cpeExtMIBCompliance2,
       "cpeExtMIBCompliance3": cpeExtMIBCompliance3,
       "cpeExtMIBCompliance4": cpeExtMIBCompliance4,
       "cpeExtMIBCompliance5": cpeExtMIBCompliance5,
       "cpeExtMIBCompliance6": cpeExtMIBCompliance6,
       "cpeExtMIBGroups": cpeExtMIBGroups,
       "cpeExtPsePortGroup": cpeExtPsePortGroup,
       "cpeExtPsePortGlobalConfigGroup": cpeExtPsePortGlobalConfigGroup,
       "cpeExtPsePortPwrMonitorGroup": cpeExtPsePortPwrMonitorGroup,
       "cpeExtMainPseGroup": cpeExtMainPseGroup,
       "cpeExtPortEntityIndexGroup": cpeExtPortEntityIndexGroup,
       "cpeExtPortPolicingGroup": cpeExtPortPolicingGroup,
       "cpeExtPdStatsGroup": cpeExtPdStatsGroup,
       "cpeExtMainPseGroup2": cpeExtMainPseGroup2,
       "cpeExtPseGrpPwrGroup": cpeExtPseGrpPwrGroup,
       "cpeExtPortPolicingActionGroup": cpeExtPortPolicingActionGroup,
       "cpeExtPortPwrManAllocGroup": cpeExtPortPwrManAllocGroup,
       "cpeExtPolicingNotifEnableGroup": cpeExtPolicingNotifEnableGroup,
       "cpeExtPolicingNotifGroup": cpeExtPolicingNotifGroup,
       "cpeExtPowerPriorityGroup": cpeExtPowerPriorityGroup,
       "cpeExtPsePortLldpGroup": cpeExtPsePortLldpGroup,
       "cpeExtPsePortCapabilitiesGroup": cpeExtPsePortCapabilitiesGroup,
       "cpeExtPsePortLldpPowerGroup": cpeExtPsePortLldpPowerGroup,
       "cpeExtPseInfoPwrGroup": cpeExtPseInfoPwrGroup}
)
