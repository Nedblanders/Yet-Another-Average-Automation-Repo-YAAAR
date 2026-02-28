# SNMP MIB module (CISCO-OPTICAL-MONITORING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OPTICAL-MONITORING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:32 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoOpticalMonitoringMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83)
)
if mibBuilder.loadTexts:
    ciscoOpticalMonitoringMIB.setRevisions(
        ("2001-12-04 11:30",)
    )
if mibBuilder.loadTexts:
    ciscoOpticalMonitoringMIB.setLastUpdated("200112041130Z")
if mibBuilder.loadTexts:
    ciscoOpticalMonitoringMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOpticalMonitoringMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: gsr-netman@cisco.com")
if mibBuilder.loadTexts:
    ciscoOpticalMonitoringMIB.setDescription("This MIB module is used to monitor optical parameters of a network element.This MIB deals with the operating parameters of the optical layer. The optical layer is a term that defines all the devices/systems that deal with the conversion of data in it's electrical form to optical form, transmission of the optical data, reception, and finally re-conversion to electrical signals.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoOpticalMonMIBObjects_ObjectIdentity = ObjectIdentity
ciscoOpticalMonMIBObjects = _CiscoOpticalMonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1)
)
_ComParameters_ObjectIdentity = ObjectIdentity
comParameters = _ComParameters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1)
)
_ComParametersTable_Object = MibTable
comParametersTable = _ComParametersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1)
)
if mibBuilder.loadTexts:
    comParametersTable.setStatus("current")
if mibBuilder.loadTexts:
    comParametersTable.setReference("ITU recommendations G.783, G.784, G.953")
if mibBuilder.loadTexts:
    comParametersTable.setDescription("This table lists the instrumented parameters of all interfaces on the network element whose optical parameters are to be monitored.")
_ComParametersEntry_Object = MibTableRow
comParametersEntry = _ComParametersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1)
)
comParametersEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    comParametersEntry.setStatus("current")
if mibBuilder.loadTexts:
    comParametersEntry.setDescription("Only the ifIndices of optical interfaces whose parameters need to be monitored will be used to index this table.")


class _ComTxBiasCurrent_Type(Integer32):
    """Custom type comTxBiasCurrent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_ComTxBiasCurrent_Type.__name__ = "Integer32"
_ComTxBiasCurrent_Object = MibTableColumn
comTxBiasCurrent = _ComTxBiasCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 1),
    _ComTxBiasCurrent_Type()
)
comTxBiasCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comTxBiasCurrent.setStatus("current")
if mibBuilder.loadTexts:
    comTxBiasCurrent.setUnits("milliamps")
if mibBuilder.loadTexts:
    comTxBiasCurrent.setDescription("This holds the value of the laser diode forward bias current for the interface being instrumented, and is an indication of the Tx optical power.")
_ComTxPowerSupported_Type = TruthValue
_ComTxPowerSupported_Object = MibTableColumn
comTxPowerSupported = _ComTxPowerSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 2),
    _ComTxPowerSupported_Type()
)
comTxPowerSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comTxPowerSupported.setStatus("current")
if mibBuilder.loadTexts:
    comTxPowerSupported.setDescription("Boolean to indicate if the interface being instrumented supports comTxPower. comTxPowerSupported is set to true if the interface supports the comTxPower object, and set to false otherwise.")


class _ComTxPower_Type(Integer32):
    """Custom type comTxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_ComTxPower_Type.__name__ = "Integer32"
_ComTxPower_Object = MibTableColumn
comTxPower = _ComTxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 3),
    _ComTxPower_Type()
)
comTxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comTxPower.setStatus("current")
if mibBuilder.loadTexts:
    comTxPower.setUnits("microWatts")
if mibBuilder.loadTexts:
    comTxPower.setDescription("This object holds the value of the transmitter optical power for the interface being instrumented. The optical is proportional to the laser diode current. This object makes sense only if comTxPowerSupported is true. All values must be converted to microWatts.")
_ComTxLaserTempSupported_Type = TruthValue
_ComTxLaserTempSupported_Object = MibTableColumn
comTxLaserTempSupported = _ComTxLaserTempSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 4),
    _ComTxLaserTempSupported_Type()
)
comTxLaserTempSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comTxLaserTempSupported.setStatus("current")
if mibBuilder.loadTexts:
    comTxLaserTempSupported.setDescription("Boolean to indicate if the interface being instrumented supports comTxLaserTemp. comTxLaserTempSupported is set to true if the interface supports the comTxLaserTemp object, and set to false otherwise.")


class _ComTxLaserTemp_Type(Integer32):
    """Custom type comTxLaserTemp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-253, 200),
    )


_ComTxLaserTemp_Type.__name__ = "Integer32"
_ComTxLaserTemp_Object = MibTableColumn
comTxLaserTemp = _ComTxLaserTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 5),
    _ComTxLaserTemp_Type()
)
comTxLaserTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comTxLaserTemp.setStatus("current")
if mibBuilder.loadTexts:
    comTxLaserTemp.setUnits(" Degree Centigrade")
if mibBuilder.loadTexts:
    comTxLaserTemp.setDescription("This object holds the value of the transmitter laser diode temperature for the interface being instrumented. This object indicates the health of the transmitter.")


class _ComRxPowerACDC_Type(Integer32):
    """Custom type comRxPowerACDC based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_ComRxPowerACDC_Type.__name__ = "Integer32"
_ComRxPowerACDC_Object = MibTableColumn
comRxPowerACDC = _ComRxPowerACDC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 6),
    _ComRxPowerACDC_Type()
)
comRxPowerACDC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comRxPowerACDC.setStatus("current")
if mibBuilder.loadTexts:
    comRxPowerACDC.setUnits("microWatts")
if mibBuilder.loadTexts:
    comRxPowerACDC.setDescription("This object holds the value of the total power (AC + DC) at the optical Rx of the interface. All values must be converted to microWatts.")
_ComRxPowerACSupported_Type = TruthValue
_ComRxPowerACSupported_Object = MibTableColumn
comRxPowerACSupported = _ComRxPowerACSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 7),
    _ComRxPowerACSupported_Type()
)
comRxPowerACSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comRxPowerACSupported.setStatus("current")
if mibBuilder.loadTexts:
    comRxPowerACSupported.setDescription("Boolean to indicate if comRxPowerAC is supported by the interface being instrumented. comRxPowerACSupported is set to true if the interface supports the comRxPowerAC object,and set to false otherwise.")


class _ComRxPowerAC_Type(Integer32):
    """Custom type comRxPowerAC based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_ComRxPowerAC_Type.__name__ = "Integer32"
_ComRxPowerAC_Object = MibTableColumn
comRxPowerAC = _ComRxPowerAC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 1, 1, 1, 1, 8),
    _ComRxPowerAC_Type()
)
comRxPowerAC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    comRxPowerAC.setStatus("current")
if mibBuilder.loadTexts:
    comRxPowerAC.setUnits("microWatts")
if mibBuilder.loadTexts:
    comRxPowerAC.setDescription("This object holds the value of the AC power at the optical Receiver of the interface. Not all interfaces support this object.This object makes sense only if comRxPowerACSupported is true. All values must be converted to microWatts.")
_CiscoOpticalMonMIBNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoOpticalMonMIBNotifPrefix = _CiscoOpticalMonMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 2)
)
_CiscoOpticalMonMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoOpticalMonMIBNotifications = _CiscoOpticalMonMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 2, 0)
)
_CiscoOpticalMonMIBConformance_ObjectIdentity = ObjectIdentity
ciscoOpticalMonMIBConformance = _CiscoOpticalMonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 3)
)
_CiscoOpticalMonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoOpticalMonMIBCompliances = _CiscoOpticalMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 3, 1)
)
_CiscoOpticalMonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoOpticalMonMIBGroups = _CiscoOpticalMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 3, 2)
)

# Managed Objects groups

ciscoOpticalMonMIBParamGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 3, 2, 1)
)
ciscoOpticalMonMIBParamGroup.setObjects(
      *(("CISCO-OPTICAL-MONITORING-MIB", "comTxBiasCurrent"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comTxPowerSupported"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comTxPower"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comTxLaserTempSupported"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comTxLaserTemp"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comRxPowerACDC"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comRxPowerACSupported"),
        ("CISCO-OPTICAL-MONITORING-MIB", "comRxPowerAC"))
)
if mibBuilder.loadTexts:
    ciscoOpticalMonMIBParamGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoOpticalMonMIBParamGroup.setDescription("Parameters of the optical interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoOpticalMonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 83, 3, 1, 1)
)
ciscoOpticalMonMIBCompliance.setObjects(
    ("CISCO-OPTICAL-MONITORING-MIB", "ciscoOpticalMonMIBParamGroup")
)
if mibBuilder.loadTexts:
    ciscoOpticalMonMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoOpticalMonMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Optical Monitoring MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OPTICAL-MONITORING-MIB",
    **{"ciscoOpticalMonitoringMIB": ciscoOpticalMonitoringMIB,
       "ciscoOpticalMonMIBObjects": ciscoOpticalMonMIBObjects,
       "comParameters": comParameters,
       "comParametersTable": comParametersTable,
       "comParametersEntry": comParametersEntry,
       "comTxBiasCurrent": comTxBiasCurrent,
       "comTxPowerSupported": comTxPowerSupported,
       "comTxPower": comTxPower,
       "comTxLaserTempSupported": comTxLaserTempSupported,
       "comTxLaserTemp": comTxLaserTemp,
       "comRxPowerACDC": comRxPowerACDC,
       "comRxPowerACSupported": comRxPowerACSupported,
       "comRxPowerAC": comRxPowerAC,
       "ciscoOpticalMonMIBNotifPrefix": ciscoOpticalMonMIBNotifPrefix,
       "ciscoOpticalMonMIBNotifications": ciscoOpticalMonMIBNotifications,
       "ciscoOpticalMonMIBConformance": ciscoOpticalMonMIBConformance,
       "ciscoOpticalMonMIBCompliances": ciscoOpticalMonMIBCompliances,
       "ciscoOpticalMonMIBCompliance": ciscoOpticalMonMIBCompliance,
       "ciscoOpticalMonMIBGroups": ciscoOpticalMonMIBGroups,
       "ciscoOpticalMonMIBParamGroup": ciscoOpticalMonMIBParamGroup}
)
