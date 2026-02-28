# SNMP MIB module (CISCO-SERVICE-CONTROLLER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SERVICE-CONTROLLER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:58 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoServiceControllerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 667)
)
if mibBuilder.loadTexts:
    ciscoServiceControllerMIB.setRevisions(
        ("2011-03-03 00:00",
         "2008-08-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoServiceControllerMIB.setLastUpdated("201103030000Z")
if mibBuilder.loadTexts:
    ciscoServiceControllerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoServiceControllerMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-excelsior-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoServiceControllerMIB.setDescription("This MIB module defines objects describing traffic controllers used by a service control entity. A service control entity is a network device which monitors and controls traffic. The service control enitity is used as a platform for different service control applications which may perform monitoring operations beyond packet counting and delve deeper into the contents of network traffic, such as deep packet inspection. It provides programmable stateful inspection of bidirectional traffic flows, maps these flows to users or subscribers, and can control traffic flow according to different attributes. A service control entity traffic controller can act as a rather simple policer or implement more complicated logic in controlling traffic, up to actual applicative attributes of the traffic itself. The global service controller is a controller component implemented by the service control entity, which acts as a rather simple policer for traffic transiting through the service control entity. A global service controller may be configured per service control entity interface with a configurable bandwidth limitation. The controller is responsible for the enforcement of the bandwith limitation configured in the service control entity. Aggregative global controller is a mechanism that allows dynamic bandwidth allocation between two global controllers that reside on the same direction of two links. Regularly, a global controller is configured per physical port. When aggregative global controller is configured, the relevant per-port global controllers are configured dynamically and automatically by the aggregative global controller mechanism. Primary bandwidth controller controls the total of subscriber traffic and manage the number of bandwidth controller. Its main properties are committed information rate, peak information rate, and relative priority.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoServiceControlMIBObjects_ObjectIdentity = ObjectIdentity
ciscoServiceControlMIBObjects = _CiscoServiceControlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0)
)
_CscGlobalControllersTable_Object = MibTable
cscGlobalControllersTable = _CscGlobalControllersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1)
)
if mibBuilder.loadTexts:
    cscGlobalControllersTable.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersTable.setDescription("This table contains data for each global service controller in the service control entity. The table has an expansion dependent relationship on the entPhysicalTable, containing zero or more rows for each physical entity.")
_CscGlobalControllersEntry_Object = MibTableRow
cscGlobalControllersEntry = _CscGlobalControllersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1)
)
cscGlobalControllersEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROLLER-MIB", "cscGlobalControllersIndex"),
)
if mibBuilder.loadTexts:
    cscGlobalControllersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersEntry.setDescription("This entry contains the operational data for the global service controller associated with the service control entity identified by its assigned entPhysicalIndex. Each entry uniquely identifies a global controller by its index. The")


class _CscGlobalControllersIndex_Type(Unsigned32):
    """Custom type cscGlobalControllersIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CscGlobalControllersIndex_Type.__name__ = "Unsigned32"
_CscGlobalControllersIndex_Object = MibTableColumn
cscGlobalControllersIndex = _CscGlobalControllersIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1, 1),
    _CscGlobalControllersIndex_Type()
)
cscGlobalControllersIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscGlobalControllersIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a global service controller.")
_CscGlobalControllersId_Type = Unsigned32
_CscGlobalControllersId_Object = MibTableColumn
cscGlobalControllersId = _CscGlobalControllersId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1, 2),
    _CscGlobalControllersId_Type()
)
cscGlobalControllersId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cscGlobalControllersId.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersId.setDescription("This object indicates the unique id assigned to this global controller by the service control entity.")


class _CscGlobalControllersDescription_Type(SnmpAdminString):
    """Custom type cscGlobalControllersDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CscGlobalControllersDescription_Type.__name__ = "SnmpAdminString"
_CscGlobalControllersDescription_Object = MibTableColumn
cscGlobalControllersDescription = _CscGlobalControllersDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1, 3),
    _CscGlobalControllersDescription_Type()
)
cscGlobalControllersDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cscGlobalControllersDescription.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersDescription.setDescription("This object indicates a human readable string which is the name associated with this global service controller.")


class _CscGlobalControllersBandwidthUnits_Type(Integer32):
    """Custom type cscGlobalControllersBandwidthUnits based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("kbps", 1),
          ("mbps", 2))
    )


_CscGlobalControllersBandwidthUnits_Type.__name__ = "Integer32"
_CscGlobalControllersBandwidthUnits_Object = MibTableColumn
cscGlobalControllersBandwidthUnits = _CscGlobalControllersBandwidthUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1, 4),
    _CscGlobalControllersBandwidthUnits_Type()
)
cscGlobalControllersBandwidthUnits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cscGlobalControllersBandwidthUnits.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersBandwidthUnits.setDescription("An enumerated value which identifies the units for cscGlobalControllersBandwidth value, such as 'kbps' (kilobit per second), 'mbps' (megabit per second), etc.")


class _CscGlobalControllersBandwidth_Type(Unsigned32):
    """Custom type cscGlobalControllersBandwidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CscGlobalControllersBandwidth_Type.__name__ = "Unsigned32"
_CscGlobalControllersBandwidth_Object = MibTableColumn
cscGlobalControllersBandwidth = _CscGlobalControllersBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1, 5),
    _CscGlobalControllersBandwidth_Type()
)
cscGlobalControllersBandwidth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cscGlobalControllersBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersBandwidth.setDescription("This object indicates the bandwidth limitation for this global controller to enforce. The units of cscGlobalControllersBandwidth are indicated by the value of cscGlobalControllersBandwidthUnits.")


class _CscGlobalControllersUtilization_Type(Unsigned32):
    """Custom type cscGlobalControllersUtilization based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CscGlobalControllersUtilization_Type.__name__ = "Unsigned32"
_CscGlobalControllersUtilization_Object = MibTableColumn
cscGlobalControllersUtilization = _CscGlobalControllersUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 1, 1, 6),
    _CscGlobalControllersUtilization_Type()
)
cscGlobalControllersUtilization.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cscGlobalControllersUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cscGlobalControllersUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    cscGlobalControllersUtilization.setDescription("This object specifies the percentage of utilized bandwidth of the controller out of the configured bandwidth limitation by the cscGlobalControllersBandwidth. For example, if cscGlobalControllersBandwidth = 1000 kbps and cscGlobalControllersUtilization = 65%, then the current utilization of this controller is 650 kbps.")
_CscAggregativeGlobalControllersTable_Object = MibTable
cscAggregativeGlobalControllersTable = _CscAggregativeGlobalControllersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 2)
)
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersTable.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersTable.setDescription("This table lists the aggregative global controller associated with the service controller entity.")
_CscAggregativeGlobalControllersEntry_Object = MibTableRow
cscAggregativeGlobalControllersEntry = _CscAggregativeGlobalControllersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 2, 1)
)
cscAggregativeGlobalControllersEntry.setIndexNames(
    (0, "CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersSide"),
    (0, "CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersAgcId"),
)
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersEntry.setDescription("This entry contains the operational data for the aggregative global controller associated with the service control entity. Each entry uniquely identifies an aggregative global controller by its indices.")


class _CscAggregativeGlobalControllersSide_Type(Integer32):
    """Custom type cscAggregativeGlobalControllersSide based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("subscriber", 1),
          ("network", 2))
    )


_CscAggregativeGlobalControllersSide_Type.__name__ = "Integer32"
_CscAggregativeGlobalControllersSide_Object = MibTableColumn
cscAggregativeGlobalControllersSide = _CscAggregativeGlobalControllersSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 2, 1, 1),
    _CscAggregativeGlobalControllersSide_Type()
)
cscAggregativeGlobalControllersSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersSide.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersSide.setDescription("This object indicates the direction of flow (subscriber side or network side).")


class _CscAggregativeGlobalControllersAgcId_Type(Unsigned32):
    """Custom type cscAggregativeGlobalControllersAgcId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CscAggregativeGlobalControllersAgcId_Type.__name__ = "Unsigned32"
_CscAggregativeGlobalControllersAgcId_Object = MibTableColumn
cscAggregativeGlobalControllersAgcId = _CscAggregativeGlobalControllersAgcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 2, 1, 2),
    _CscAggregativeGlobalControllersAgcId_Type()
)
cscAggregativeGlobalControllersAgcId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersAgcId.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersAgcId.setDescription("This object indicates an arbitrary integer-value that uniquely identifies an aggregative global controller.")
_CscAggregativeGlobalControllersLimit_Type = Gauge32
_CscAggregativeGlobalControllersLimit_Object = MibTableColumn
cscAggregativeGlobalControllersLimit = _CscAggregativeGlobalControllersLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 2, 1, 3),
    _CscAggregativeGlobalControllersLimit_Type()
)
cscAggregativeGlobalControllersLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLimit.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLimit.setUnits("kbps")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLimit.setDescription("This object specifies the bandwidth limit of an aggregative global controller.")
_CscAggregativeGlobalControllersRate_Type = Gauge32
_CscAggregativeGlobalControllersRate_Object = MibTableColumn
cscAggregativeGlobalControllersRate = _CscAggregativeGlobalControllersRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 2, 1, 4),
    _CscAggregativeGlobalControllersRate_Type()
)
cscAggregativeGlobalControllersRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersRate.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersRate.setUnits("kbps")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersRate.setDescription("This object specifies the bandwidth rate of an aggregative global controller.")
_CscAggregativeGlobalControllersLinkTable_Object = MibTable
cscAggregativeGlobalControllersLinkTable = _CscAggregativeGlobalControllersLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3)
)
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkTable.setDescription("This table provides information regarding the aggregative global controller related configuration per link.")
_CscAggregativeGlobalControllersLinkEntry_Object = MibTableRow
cscAggregativeGlobalControllersLinkEntry = _CscAggregativeGlobalControllersLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1)
)
cscAggregativeGlobalControllersLinkEntry.setIndexNames(
    (0, "CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersLinkIndex"),
    (0, "CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersLinkSide"),
    (0, "CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersLinkAgcId"),
)
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkEntry.setDescription("This entry contains the operational data for the aggregative global controller associated with the service control entity identified by its assigned link number. Each entry uniquely identifies an aggregative global controller by its indices. The link on a service control engine joins subscriber side to network side.")


class _CscAggregativeGlobalControllersLinkIndex_Type(Unsigned32):
    """Custom type cscAggregativeGlobalControllersLinkIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CscAggregativeGlobalControllersLinkIndex_Type.__name__ = "Unsigned32"
_CscAggregativeGlobalControllersLinkIndex_Object = MibTableColumn
cscAggregativeGlobalControllersLinkIndex = _CscAggregativeGlobalControllersLinkIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 1),
    _CscAggregativeGlobalControllersLinkIndex_Type()
)
cscAggregativeGlobalControllersLinkIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a link.")


class _CscAggregativeGlobalControllersLinkSide_Type(Integer32):
    """Custom type cscAggregativeGlobalControllersLinkSide based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("subscriber", 1),
          ("network", 2))
    )


_CscAggregativeGlobalControllersLinkSide_Type.__name__ = "Integer32"
_CscAggregativeGlobalControllersLinkSide_Object = MibTableColumn
cscAggregativeGlobalControllersLinkSide = _CscAggregativeGlobalControllersLinkSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 2),
    _CscAggregativeGlobalControllersLinkSide_Type()
)
cscAggregativeGlobalControllersLinkSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkSide.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkSide.setDescription("This object indicates the direction of flow (subscriber side or network side).")


class _CscAggregativeGlobalControllersLinkAgcId_Type(Unsigned32):
    """Custom type cscAggregativeGlobalControllersLinkAgcId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CscAggregativeGlobalControllersLinkAgcId_Type.__name__ = "Unsigned32"
_CscAggregativeGlobalControllersLinkAgcId_Object = MibTableColumn
cscAggregativeGlobalControllersLinkAgcId = _CscAggregativeGlobalControllersLinkAgcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 3),
    _CscAggregativeGlobalControllersLinkAgcId_Type()
)
cscAggregativeGlobalControllersLinkAgcId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkAgcId.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkAgcId.setDescription("This object indicates an arbitrary integer-value that uniquely identifies an aggregative global controller.")
_CscAggregativeGlobalControllersLinkEnforcedRate_Type = Gauge32
_CscAggregativeGlobalControllersLinkEnforcedRate_Object = MibTableColumn
cscAggregativeGlobalControllersLinkEnforcedRate = _CscAggregativeGlobalControllersLinkEnforcedRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 4),
    _CscAggregativeGlobalControllersLinkEnforcedRate_Type()
)
cscAggregativeGlobalControllersLinkEnforcedRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkEnforcedRate.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkEnforcedRate.setUnits("kbps")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersLinkEnforcedRate.setDescription("This object specifies the enforced rate which is the rate that each bandwidth controller, primary bandwidth controller seek to attain, taking into account external constraints. The types of external constraint are global controller, physical port, primary bandwidth controller.")
_CscAggregativeGlobalControllersCommittedInformationRate_Type = Gauge32
_CscAggregativeGlobalControllersCommittedInformationRate_Object = MibTableColumn
cscAggregativeGlobalControllersCommittedInformationRate = _CscAggregativeGlobalControllersCommittedInformationRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 5),
    _CscAggregativeGlobalControllersCommittedInformationRate_Type()
)
cscAggregativeGlobalControllersCommittedInformationRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersCommittedInformationRate.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersCommittedInformationRate.setUnits("kbps")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersCommittedInformationRate.setDescription("This object specifies the committed information rate which is the aggregate rate that the bandwidth controller is committed to supply to its controlled flows. In all cases, the system will do its utmost to ensure that committed rate is not harmed. This cannot be guaranteed in cases of oversubscription of committed rate in the system as a whole.")
_CscAggregativeGlobalControllersPeakInformationRate_Type = Gauge32
_CscAggregativeGlobalControllersPeakInformationRate_Object = MibTableColumn
cscAggregativeGlobalControllersPeakInformationRate = _CscAggregativeGlobalControllersPeakInformationRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 6),
    _CscAggregativeGlobalControllersPeakInformationRate_Type()
)
cscAggregativeGlobalControllersPeakInformationRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersPeakInformationRate.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersPeakInformationRate.setUnits("kbps")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersPeakInformationRate.setDescription("This object specifies peak information rate which is the peak aggregate rate of the controlled flows. Aggregate rate means the total bandwidth of all controlled flows.")


class _CscAggregativeGlobalControllersAssuranceLevel_Type(Unsigned32):
    """Custom type cscAggregativeGlobalControllersAssuranceLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CscAggregativeGlobalControllersAssuranceLevel_Type.__name__ = "Unsigned32"
_CscAggregativeGlobalControllersAssuranceLevel_Object = MibTableColumn
cscAggregativeGlobalControllersAssuranceLevel = _CscAggregativeGlobalControllersAssuranceLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 0, 3, 1, 7),
    _CscAggregativeGlobalControllersAssuranceLevel_Type()
)
cscAggregativeGlobalControllersAssuranceLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersAssuranceLevel.setStatus("current")
if mibBuilder.loadTexts:
    cscAggregativeGlobalControllersAssuranceLevel.setDescription("This object specifies assurance level which is the bandwidth controller strength in the competition over bandwidth in case of congestion. Assured level controls how fast Enforced rate would decrease from peak information rate to committed information rate as congestion builds, or increase from committed information rate to peak information rate as congestion decreases. A higher assured level ensures a higher enforced rate compared to a similar bandwidth controller with a lower assured level.")
_CiscoServiceControlMIBConform_ObjectIdentity = ObjectIdentity
ciscoServiceControlMIBConform = _CiscoServiceControlMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1)
)
_CiscoServiceControlMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoServiceControlMIBCompliances = _CiscoServiceControlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1, 1)
)
_CiscoServiceControlMIBObjectGroups_ObjectIdentity = ObjectIdentity
ciscoServiceControlMIBObjectGroups = _CiscoServiceControlMIBObjectGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1, 2)
)

# Managed Objects groups

ciscoServiceControlMIBGlobalControllersObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1, 2, 1)
)
ciscoServiceControlMIBGlobalControllersObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROLLER-MIB", "cscGlobalControllersDescription"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscGlobalControllersBandwidth"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscGlobalControllersUtilization"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscGlobalControllersBandwidthUnits"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscGlobalControllersId"))
)
if mibBuilder.loadTexts:
    ciscoServiceControlMIBGlobalControllersObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoServiceControlMIBGlobalControllersObjectGroup.setDescription("This group is a collection of objects that describes the global controllers statistics for service control entity.")

ciscoServiceControlAGCMIBObjectGroups = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1, 2, 2)
)
ciscoServiceControlAGCMIBObjectGroups.setObjects(
      *(("CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersLimit"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersRate"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersLinkEnforcedRate"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersPeakInformationRate"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersCommittedInformationRate"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "cscAggregativeGlobalControllersAssuranceLevel"))
)
if mibBuilder.loadTexts:
    ciscoServiceControlAGCMIBObjectGroups.setStatus("current")
if mibBuilder.loadTexts:
    ciscoServiceControlAGCMIBObjectGroups.setDescription("This group is a collection of objects that describes the aggregative global controller for service control entity.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoServiceControlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1, 1, 1)
)
ciscoServiceControlMIBCompliance.setObjects(
    ("CISCO-SERVICE-CONTROLLER-MIB", "ciscoServiceControlMIBGlobalControllersObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoServiceControlMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoServiceControlMIBCompliance.setDescription("The compliance statement for SNMP entities that implement version 1 of the Cisco Service Controller MIB.")

ciscoServiceControlMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 667, 1, 1, 2)
)
ciscoServiceControlMIBComplianceRev1.setObjects(
      *(("CISCO-SERVICE-CONTROLLER-MIB", "ciscoServiceControlMIBGlobalControllersObjectGroup"),
        ("CISCO-SERVICE-CONTROLLER-MIB", "ciscoServiceControlAGCMIBObjectGroups"))
)
if mibBuilder.loadTexts:
    ciscoServiceControlMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoServiceControlMIBComplianceRev1.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-SERVICE-CONTROLLER-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SERVICE-CONTROLLER-MIB",
    **{"ciscoServiceControllerMIB": ciscoServiceControllerMIB,
       "ciscoServiceControlMIBObjects": ciscoServiceControlMIBObjects,
       "cscGlobalControllersTable": cscGlobalControllersTable,
       "cscGlobalControllersEntry": cscGlobalControllersEntry,
       "cscGlobalControllersIndex": cscGlobalControllersIndex,
       "cscGlobalControllersId": cscGlobalControllersId,
       "cscGlobalControllersDescription": cscGlobalControllersDescription,
       "cscGlobalControllersBandwidthUnits": cscGlobalControllersBandwidthUnits,
       "cscGlobalControllersBandwidth": cscGlobalControllersBandwidth,
       "cscGlobalControllersUtilization": cscGlobalControllersUtilization,
       "cscAggregativeGlobalControllersTable": cscAggregativeGlobalControllersTable,
       "cscAggregativeGlobalControllersEntry": cscAggregativeGlobalControllersEntry,
       "cscAggregativeGlobalControllersSide": cscAggregativeGlobalControllersSide,
       "cscAggregativeGlobalControllersAgcId": cscAggregativeGlobalControllersAgcId,
       "cscAggregativeGlobalControllersLimit": cscAggregativeGlobalControllersLimit,
       "cscAggregativeGlobalControllersRate": cscAggregativeGlobalControllersRate,
       "cscAggregativeGlobalControllersLinkTable": cscAggregativeGlobalControllersLinkTable,
       "cscAggregativeGlobalControllersLinkEntry": cscAggregativeGlobalControllersLinkEntry,
       "cscAggregativeGlobalControllersLinkIndex": cscAggregativeGlobalControllersLinkIndex,
       "cscAggregativeGlobalControllersLinkSide": cscAggregativeGlobalControllersLinkSide,
       "cscAggregativeGlobalControllersLinkAgcId": cscAggregativeGlobalControllersLinkAgcId,
       "cscAggregativeGlobalControllersLinkEnforcedRate": cscAggregativeGlobalControllersLinkEnforcedRate,
       "cscAggregativeGlobalControllersCommittedInformationRate": cscAggregativeGlobalControllersCommittedInformationRate,
       "cscAggregativeGlobalControllersPeakInformationRate": cscAggregativeGlobalControllersPeakInformationRate,
       "cscAggregativeGlobalControllersAssuranceLevel": cscAggregativeGlobalControllersAssuranceLevel,
       "ciscoServiceControlMIBConform": ciscoServiceControlMIBConform,
       "ciscoServiceControlMIBCompliances": ciscoServiceControlMIBCompliances,
       "ciscoServiceControlMIBCompliance": ciscoServiceControlMIBCompliance,
       "ciscoServiceControlMIBComplianceRev1": ciscoServiceControlMIBComplianceRev1,
       "ciscoServiceControlMIBObjectGroups": ciscoServiceControlMIBObjectGroups,
       "ciscoServiceControlMIBGlobalControllersObjectGroup": ciscoServiceControlMIBGlobalControllersObjectGroup,
       "ciscoServiceControlAGCMIBObjectGroups": ciscoServiceControlAGCMIBObjectGroups}
)
